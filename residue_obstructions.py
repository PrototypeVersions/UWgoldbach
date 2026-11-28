"""Run exact single-modulus and joint-modulus tests on central even targets."""
import argparse
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from math import gcd, prod

from arch_margins import endpoint_weights, least_factors


MODULI = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def packed_margins(x, w, least):
    """All 4D scores for sums in [2X,4X], from one exact integer convolution."""
    width = ((8 * (x + 1)).bit_length() + 7) // 8
    base = 1 << (8 * width)

    def pack(values):
        return int.from_bytes(b''.join(v.to_bytes(width, 'little') for v in values), 'little')

    support = range(x, 2 * x + 1)
    weights = pack(w.get(i, 0) for i in support)
    primes = pack(int(least[i] == i) for i in support)
    length = 2 * x + 1
    bias = (base // 2).to_bytes(width, 'little') * length
    encoded = weights * (4 * primes - weights) + int.from_bytes(bias, 'little')
    result = encoded.to_bytes(width * length, 'little')
    return [int.from_bytes(result[i:i + width], 'little') - base // 2
            for i in range(0, len(result), width)]


def arch_rows(x, n, w, least):
    """One record per unordered positive-weight row, with ordered multiplicities."""
    rows = []
    for a in range(max(x, n - 2 * x), n // 2 + 1):
        b = n - a
        if not w.get(a) or not w.get(b):
            continue
        copies = 1 + int(a != b)
        mass = copies * w[a] * w[b]
        sided = copies * 2 * (int(a == least[a]) * w[b] + int(b == least[b]) * w[a])
        rows.append((a, b, mass, sided - mass))
    return rows


def class_data(rows, modulus):
    totals, margins = Counter(), Counter()
    for a, b, t, score in rows:
        key = min(a % modulus, b % modulus)
        totals[key] += t
        margins[key] += score
    return totals, margins


def margins_by_class(rows, modulus):
    return class_data(rows, modulus)[1]


def joint_cut(rows, m, k, left, right):
    """Maximize the cut lower bound when both partitions have only deficits."""
    assert max(left.values(), default=0) <= 0 and max(right.values(), default=0) <= 0
    capacities = {i: Counter() for i in left}
    for a, b, mass, _ in rows:
        capacities[min(a % m, b % m)][min(a % k, b % k)] += mass
    best = (0, (), (), 0)
    # For fixed left selection, keep exactly the right cells cheaper to cover
    # by their overlap capacity than by their right marginal deficit.
    for size in range(1, len(left) + 1):
        for selected in combinations(left, size):
            cap = {j: sum(capacities[i][j] for i in selected) for j in right}
            other = tuple(j for j in right if cap[j] < -right[j])
            inside = sum(cap[j] for j in other)
            excess = -sum(left[i] for i in selected) + sum(
                right[j] for j in right if j not in other) - inside
            if excess > best[0]:
                best = (excess, selected, other, inside)
    return best


def margin_coefficients(rows, n, degree):
    """Exact coefficients through the specified degree in the moment test."""
    sums = [0] * (degree + 1)
    for a, _, _, score in rows:
        if score:
            label = 1 + (a - n // 2) ** 2
            power = 1
            for j in range(1, degree + 1):
                power *= label
                sums[j] -= score * power
    coeffs = [1]
    for j in range(1, degree + 1):
        top = sum((-1) ** (k - 1) * sums[k] * coeffs[j - k] for k in range(1, j + 1))
        assert top % j == 0
        coeffs.append(top // j)
    return coeffs


def audit(x):
    least = least_factors(2 * x)
    w = endpoint_weights(x, least)
    scores = packed_margins(x, w, least)
    counts = Counter()
    first_miss = None
    worst_prime = 0
    start = (5 * x + 3) // 4 * 2
    for n in range(start, 7 * x // 2 + 1, 2):
        counts['targets'] += 1
        total = scores[n - 2 * x]
        if total > 0:
            continue
        counts['nonpositive'] += 1
        rows = arch_rows(x, n, w, least)
        assert total == sum(score for _, _, _, score in rows)
        if not any(score > 0 for _, _, _, score in rows):
            counts['without_pair_in_window'] += 1
        forced_mass = sum(t for a, b, t, _ in rows if w[a] == w[b] == 1)
        if total + forced_mass > 0:
            counts['known_composites_rescue'] += 1
        hard_score = sum(d for a, b, _, d in rows if w[a] == w[b] == 2)
        counts['hard_failed'] += int(hard_score <= 0)
        if -total <= 8:
            counts['small_deficit'] += 1
            coefficient = margin_coefficients(rows, n, 1 - total)[-1]
            counts['nonzero_coefficient'] += int(coefficient != 0)
        profiles = {}
        moments = []
        sharp_pass = False
        first_winner = None
        for modulus in MODULI:
            totals, margins = class_data(rows, modulus)
            profiles[modulus] = margins
            if first_winner is None and max(margins.values(), default=0) > 0:
                first_winner = modulus
            moment = sum(d*d for d in margins.values()) + max(totals.values(), default=0)*total
            moments.append(moment)
            if not sharp_pass:
                sharp_pass = moment > 0 or total + sum(
                    Fraction(d*d, totals[j]) for j, d in margins.items()) > 0
        worst_prime = max(worst_prime, first_winner or 0)
        counts['moment_sum_failed'] += int(sum(moments) <= 0)
        counts['no_positive_moment'] += int(max(moments) <= 0)
        counts['no_sharp_moment'] += int(not sharp_pass)
        left, right = profiles[5], profiles[7]
        if any(v > 0 for v in (*left.values(), *right.values())):
            continue
        counts['both_failed'] += 1
        if joint_cut(rows, 5, 7, left, right)[0] > 0:
            counts['joint_rescue'] += 1
        if first_winner is None:
            counts['all_failed'] += 1
            first_miss = n if first_miss is None else first_miss
    print(x, *(counts[k] for k in ('targets', 'nonpositive', 'both_failed',
          'joint_rescue', 'all_failed', 'small_deficit', 'nonzero_coefficient',
          'without_pair_in_window', 'known_composites_rescue', 'hard_failed', 'moment_sum_failed', 'no_positive_moment', 'no_sharp_moment')),
          first_miss, worst_prime, flush=True)


def stress_case():
    # This scale lies just below the cutoff at which 17 ceases to be a medium factor.
    x, n = 133927, 466220
    least = least_factors(2 * x)
    w = endpoint_weights(x, least)
    rows = arch_rows(x, n, w, least)
    mods = (3, 5, 7, 11)
    marginals = [margins_by_class(rows, m) for m in mods]
    assert [max(d.values()) for d in marginals] == [-226, -92, -26, -30]
    deficit = -sum(marginals[0].values())
    cap = Counter()
    for a, b, t, _ in rows:
        cap[tuple(min(a % m, b % m) for m in mods)] += t
    peak = Fraction(0)
    for labels in product(*marginals):
        value = Fraction(prod(-d[i] for d, i in zip(marginals, labels)), deficit ** 3)
        assert 0 <= value <= cap[labels]
        if cap[labels]:
            peak = max(peak, value / cap[labels])
    known = sum(t for a, b, t, _ in rows if w[a] == w[b] == 1)
    goldbach = sum(d for _, _, _, d in rows if d > 0) // 4
    assert (deficit, known, goldbach, peak) == (226, 238, 790, Fraction(62176, 932137))
    assert max(margins_by_class(rows, 13).values()) == 50
    print('466220: deficit, known composite mass, G, largest used capacity fraction:',
          deficit / 4, known / 4, goldbach, peak)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scales', nargs='*', type=int, default=[300, 1000, 3000, 10000, 20000, 30000, 100000])
    args = parser.parse_args()
    if any(x < 100 for x in args.scales):
        parser.error('use integer scales of at least 100')
    print('X targets nonpositive failed5&7 joint_rescue failed_through31 deficit0to8 '
          'nonzero_coeff no_pair factor_rescue hard_failed sumV_failed maxV_failed sharp_failed first_all_failed '
          'largest_first_prime')
    for x in args.scales:
        audit(x)
    least = least_factors(600)
    rows = arch_rows(300, 1016, endpoint_weights(300, least), least)
    left, right = (margins_by_class(rows, m) for m in (5, 7))
    cut = joint_cut(rows, 5, 7, left, right)
    assert cut[0] == 4 and cut[3] == 8
    print('1016: quarter-unit scores by class:', sorted(left.items()), sorted(right.items()))
    print('1016: excess, left classes, right classes, overlap in quarter units:', cut)
    least = least_factors(2000)
    rows = arch_rows(1000, 3496, endpoint_weights(1000, least), least)
    assert sum(r[-1] for r in rows) == 0
    positive_mass = sum(d for _, _, _, d in rows if d > 0)
    coefficients = margin_coefficients(rows, 3496, positive_mass)
    assert coefficients[1] == -851040 and gcd(*coefficients[1:]) == 4320
    for m in MODULI:
        assert (max(margins_by_class(rows, m).values()) > 0) == (4320 % m != 0)
    stress_case()


if __name__ == '__main__':
    main()
