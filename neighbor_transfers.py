"""Check transfers from smaller Goldbach arches and an ordinary factor subtree."""
import argparse
from math import isqrt

from arch_margins import least_factors


def prime_flags(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p * p::p] = bytes((limit - p * p) // p + 1)
    return flags


def prime_pairs(total, flags):
    return [(p, total - p) for p in range(3, total // 2 + 1, 2)
            if flags[p] and flags[total - p]]


def first_transfer(total, upper_endpoints, flags):
    for moved in upper_endpoints:
        if moved > total - 3:
            break
        if flags[total - moved]:
            return moved
    return None


def scan_six(limit):
    flags = prime_flags(limit)
    upper = [p for p in range(9, limit + 1, 2) if flags[p] and flags[p - 6]]
    failures = []
    largest = (0, 0)
    for n in range(14, limit + 1, 2):
        moved = first_transfer(n, upper, flags)
        if moved is None:
            failures.append(n)
        elif moved > largest[0]:
            largest = (moved, n)
        if n <= 4000:
            independent = any(flags[p + 6] or flags[q + 6] for p, q in prime_pairs(n - 6, flags))
            assert independent == (moved is not None)
    print(f'Gap 6, {(limit - 14) // 2 + 1:,} targets from 14 through {limit:,}.')
    print(f'Failures: {failures}. Largest least moved endpoint and first target: {largest}.')


def check_examples():
    flags = prime_flags(25592)
    least = least_factors(25592)
    assert all(bool(flags[j]) == (least[j] == j) for j in range(2, 25593))
    for target, gap, expected in ((2200, 2, 34), (25592, 4, 212)):
        rows = prime_pairs(target - gap, flags)
        assert len(rows) == expected
        assert all(least[p + gap] == least[q + gap] == 3 for p, q in rows)
        winners = prime_pairs(target, flags)
        print(f'{target-gap} -> {target}: all {len(rows)} smaller pairs blocked at 3; '
              f'{len(winners)} pairs on target, including {winners[0]}.')
    target = 25592
    tree = {7589: (17, 353), 17: (5, 11), 353: (47, 179)}
    labels = [7589] + [p for children in tree.values() for p in children]
    assert len(labels) == len(set(labels))
    for p in labels:
        assert flags[p] and target % p and least[target - p] == 3
    for parent, children in tree.items():
        for child in children:
            assert parent > child and (target - parent) % child == 0
    for leaf in set(labels) - tree.keys():
        assert flags[target - 4 - leaf]
    assert all(least[2200 - p] == q for p, q in ((3, 13), (13, 3)))
    assert 53 + 2141 == 2194 and 2200 - 53 == 19 * 113
    assert all(flags[p] for p in (53, 2141, 19, 113, 2087))
    assert least[2200 - 19] == 3 and 2200 - 113 == 2087
    for n in range(4, 145, 2):
        for h in range(2, n, 2):
            for ell in (2, 3, 5, 7, 11):
                allowed = any((r * (n - h - r) * (n - r)) % ell for r in range(ell))
                obstruction = ell == 3 and (n % 3, (n - h) % 3) in ((1, 2), (2, 1))
                assert allowed != obstruction


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=10_000_000)
    args = parser.parse_args()
    if args.limit < 14:
        parser.error('use a limit of at least 14')
    check_examples()
    scan_six(args.limit)
