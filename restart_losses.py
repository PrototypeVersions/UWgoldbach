"""Audit restart histories and count Goldbach pairs reachable by an ordinary factor step."""
from collections import Counter
from itertools import combinations

from arch_experiments import prime_data
from backtracking import backtrack
from simultaneous_escape import failed_sets


def incoming(n, primes, least, factors):
    vertices = {p for p in primes if 2 < p < n - 1 and n % p}
    children = {p: factors[n - p] for p in vertices if least[n - p] < n - p}
    targets = {q for successors in children.values() for q in successors}
    return vertices, targets, children


def propagate(n, known, dead, factors):
    known = set(known)
    while True:
        extra = {p for p in dead - known if set(factors[n - p]) <= known}
        if not extra:
            return known
        known.update(extra)


def audit_histories(n, least, factors, primes):
    _, _, dead = failed_sets(n, least, factors, primes)
    reachable = {p: backtrack(n, p, factors, least)[1] for p in dead}
    groups = {frozenset(q for q in reachable[p] if p in reachable[q]) for p in dead
              if any(p in reachable[q] for q in factors[n - p])}
    by_id = {min(group): group for group in groups}
    support = {p: {r for r in by_id if r in reachable[p]} for p in dead}
    assert all(support.values())
    ideals = 0
    for size in range(len(groups) + 1):
        for choice in combinations(sorted(by_id), size):
            known_cycles = set(choice)
            if any(not support[r] <= known_cycles for r in choice):
                continue
            ideals += 1
            known = {p for p in dead if support[p] <= known_cycles}
            seeds = {q for r in choice for q in reachable[r]}
            assert known == propagate(n, seeds, dead, factors)
            for p in dead - known:
                next_cycles = known_cycles | support[p]
                next_known = {q for q in dead if support[q] <= next_cycles}
                assert next_known == propagate(n, known | reachable[p], dead, factors)
    return sorted((r, len(g)) for r, g in by_id.items()), ideals


def fresh_exponents(n, band, seen, factors, primes):
    powers = Counter()
    for b in primes:
        if not (band <= b < 2 * band and b < n - 1 and n % b):
            continue
        rem = n - b
        for q in factors[rem]:
            while rem % q == 0:
                if q not in seen and q**10 > band**9:
                    powers[q] += 1
                rem //= q
        assert rem == 1
    return powers


def progression_audit(least):
    histogram = Counter()
    for n in range(52, 210_000, 210):
        residue = next(i for i in range(21) if (i + n) % 3 == 0 and (3*i - n) % 7 == 0)
        lower = 5*n // 42 + 1
        upper = (6*n - 1) // 49
        count = 0
        for t in range(lower + (residue - lower) % 21, upper + 1, 21):
            q = n - 7*t
            b = n - 3*q
            count += all(least[p] == p for p in (b, q, t, n-t))
        histogram[count] += 1
    assert histogram == {0: 952, 1: 47, 2: 1}
    return dict(sorted(histogram.items()))


def main():
    least, factors, primes = prime_data(1_000_000)
    print('N     cyclic components (least vertex, size) / saturated failed histories')
    for n in (128, 1718, 1862, 1928, 2200, 6142):
        print(n, *audit_histories(n, least, factors, primes))

    n, root, band = 1862, 977, 11
    pair, seen = backtrack(n, root, factors, least)
    assert pair is None and len(seen) == 29
    before = fresh_exponents(n, band, set(), factors, primes)
    assert before == {617: 1, 43: 2, 41: 1}
    assert not fresh_exponents(n, band, seen, factors, primes)
    assert all(least[p] == p for p in (631, 1231)) and 631 + 1231 == n
    assert fresh_exponents(n, 22, seen, factors, primes) == {613: 1, 1831: 1, 73: 1}

    for n, root, q, t, partner in [(2200, 1249, 317, 269, 1931),
                                    (6142, 3319, 941, 743, 5399)]:
        vertices, targets, children = incoming(n, primes, least, factors)
        assert {root, q, t, partner} <= vertices
        assert {p for p in children if q in children[p]} == {root}
        assert {p for p in children if t in children[p]} == {q}
        assert {root, partner}.isdisjoint(targets)
        assert children[root] == (3, q) and children[q] == (7, t) and n - t == partner
        if n == 6142:
            assert n % 210 == 52 and least[n-3] == 7 and least[n-7] == 3
            for small in (3, 7):
                assert backtrack(n, small, factors, least)[0] is None
            assert backtrack(n, root, factors, least)[0] == (t, partner)

    n = 2270
    vertices, _, children = incoming(n, primes, least, factors)
    for root, q, t, partner in [(1277, 331, 277, 1993), (1151, 373, 271, 1999)]:
        assert {root, q, t, partner} <= vertices
        assert {p for p, child in children.items() if q in child} == {root}
        assert all(root not in child for child in children.values())
        assert children[root] == (3, q) and children[q] == (7, t) and n - t == partner

    print('Exact roots per target on the first 1000 arches congruent to 52 mod 210:',
          progression_audit(least))
    print('N      eligible primes  factor targets  Goldbach pairs  reachable pairs')
    for n in (1862, 2270, 6142, 10000, 100000, 1000000):
        vertices, targets, _ = incoming(n, primes, least, factors)
        pairs = [(p, n-p) for p in primes if p <= n//2 and least[n-p] == n-p]
        reachable_pairs = [(p, r) for p, r in pairs if p in targets or r in targets]
        # Cross-check incoming factors using possible odd cofactors instead of factoring.
        if n <= 10000:
            inverse = {q for q in vertices if any(n-k*q in vertices
                       for k in range(3, (n-3)//q + 1, 2))}
            assert targets == inverse
        print(n, len(vertices), len(targets), len(pairs), len(reachable_pairs))


if __name__ == '__main__':
    main()
