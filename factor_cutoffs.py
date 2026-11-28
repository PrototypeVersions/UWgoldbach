"""Audit how many prime pairs the fixed-arch score misses after each factor cutoff."""
import argparse
from collections import Counter
from math import isqrt

from arch_margins import endpoint_weights, least_factors
from residue_obstructions import packed_margins


def certified_multiples(x, limit, least):
    """A marked endpoint has an exhibited proper divisor at most limit."""
    seen = bytearray(2 * x + 1)
    for q in range(2, limit + 1):
        if least[q] != q:
            continue
        start = max(q * q, ((x + q - 1) // q) * q)
        if start <= 2 * x:
            seen[start::q] = bytes([1]) * ((2 * x - start) // q + 1)
    return seen


def root_floor(n, k):
    lo, hi = 0, 1
    while hi ** k <= n:
        hi *= 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def cutoffs(x):
    return (root_floor(x - 1, 3), root_floor(2 * x, 3),
            root_floor(x * x, 5), isqrt(2 * x) // 2)


def square_counts(x, mask):
    """Exact additive convolution by packing integer coefficients into digits."""
    width = ((x + 1).bit_length() + 7) // 8
    packed = b''.join(int(value).to_bytes(width, 'little') for value in mask)
    result = (int.from_bytes(packed, 'little') ** 2).to_bytes((2 * x + 1) * width, 'little')
    return [int.from_bytes(result[i:i + width], 'little') for i in range(0, len(result), width)]


def audit(x):
    least = least_factors(2 * x)
    interval = range(x, 2 * x + 1)
    primes = square_counts(x, (least[i] == i for i in interval))
    targets = range(2 * ((5 * x + 3) // 4), 7 * x // 2 + 1, 2)
    original = endpoint_weights(x, least)
    four_k = square_counts(x, (original.get(i) == 1 for i in interval))
    zero_k = sum(four_k[n - 2 * x] == 0 for n in targets)
    print(f'X={x} ({len(targets)} even targets; {zero_k} have no original double-medium row)')
    previous = None
    failed_base = []
    for j, z in enumerate(cutoffs(x)):
        seen = certified_multiples(x, z, least)
        weights = {i: 2 for i in interval if not seen[i]}
        # The score uses one-sided prime sums. The two squares independently audit it.
        scores = packed_margins(x, weights, least)
        hidden = square_counts(x, (not seen[i] and least[i] != i for i in interval))
        errors = []
        failures = []
        for n in targets:
            k = n - 2 * x
            assert scores[k] == 4 * (primes[k] - hidden[k])
            assert previous is None or hidden[k] <= previous[k]
            errors.append(hidden[k])
            if scores[k] <= 0:
                failures.append(n)
        if j == 0:
            failed_base = failures
        print(f'  limit={z}: failures={len(failures)}, total hidden={sum(errors)}, '
              f'maximum hidden={max(errors)}')
        previous = hidden
    worst = None
    lo = cutoffs(x)[0]
    for n in failed_base:
        unresolved = Counter()
        for a in range(max(x, n - 2 * x), n // 2 + 1):
            b = n - a
            if least[a] < a and least[b] < b:
                threshold = min(least[a], least[b])
                if threshold > lo:
                    unresolved[threshold] += 1 + int(a != b)
        pairs = primes[n - 2 * x]
        if pairs == 0:
            print('  no prime pair in this window:', n)
            continue
        remaining = sum(unresolved.values())
        for z, count in sorted(unresolved.items()):
            remaining -= count
            if remaining < pairs:
                candidate = (z, n)
                if worst is None or candidate > worst:
                    worst = candidate
                break
    if worst:
        print('  largest additional prime needed by a failed cube-root screen, target:', worst)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('scales', type=int, nargs='*',
                        default=[300, 1000, 3000, 10000, 20000, 30000, 100000])
    args = parser.parse_args()
    if any(x < 100 for x in args.scales):
        parser.error('use scales of at least 100')
    for x in args.scales:
        audit(x)


if __name__ == '__main__':
    main()
