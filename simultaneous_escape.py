"""Check ordinary two-branch restarts and the sets trapped by full backtracking."""
from itertools import combinations
from math import gcd

from arch_experiments import prime_data
from backtracking import backtrack


def failed_inside(n, p, known, least, factors):
    m = n - p
    return least[m] < m and all(q in known for q in factors[m])


def failed_sets(n, least, factors, primes):
    vertices = {p for p in primes if 2 < p < n - 1 and n % p}
    pair, seed = backtrack(n, 3, factors, least)
    assert pair is None
    forced = set(seed)
    while True:
        additions = {p for p in vertices - forced if failed_inside(n, p, forced, least, factors)}
        if not additions:
            break
        forced.update(additions)

    greatest = vertices.copy()
    while True:
        smaller = {p for p in greatest if failed_inside(n, p, greatest, least, factors)}
        if smaller == greatest:
            break
        greatest = smaller

    # Cross-check the greatest fixed point by an independent path search at every seed.
    for p in vertices:
        result, _ = backtrack(n, p, factors, least)
        assert (result is None) == (p in greatest)
    assert seed <= forced <= greatest
    return seed, forced, greatest


def check_branches(n, p, b, c, seen, least, factors):
    assert 2 * p > n and 4 * p < 3 * n
    assert all(least[u] == u and u not in seen for u in (p, b, c))
    assert b != c and (n - p) % (b * c) == 0
    partners = (n - p, n - b, n - c)
    assert all(gcd(a, d) == 1 for a, d in combinations(partners, 2))
    assert all(not seen.intersection(factors[x]) for x in partners[1:])
    print(f'{n}: root {p}, factors {factors[n-p]}, children {b}, {c}; '
          f'next factorizations have distinct primes {factors[n-b]}, {factors[n-c]}.')


def main():
    least, factors, primes = prime_data(6142)
    assert 106 == 29 + 7 * 11 and 90 == 29 + 61 and 61 == 7 * 11 - 16
    assert all(least[p] == p for p in (29, 7, 11, 61))
    assert all((106 - 1) % t == (106**2 - 16) % t == 0 for t in (3, 5))
    assert least[106 - 7] == 3 and least[106 - 11] == 5

    cases = (128, 1718, 1862, 1928, 2200, 6142)
    print('N     from 3   after adding forced parents   all failed starts')
    for n in cases:
        seed, forced, greatest = failed_sets(n, least, factors, primes)
        print(f'{n:4} {len(seed):7} {len(forced):28} {len(greatest):19}')
        if n == 2200:
            assert forced == {3, 13, 1471, 1693, 2083, 2161}
        if n == 6142:
            check_branches(n, 3271, 11, 29, forced, least, factors)
            assert 3 in forced and n - 3271 == 3**2 * 11 * 29
    check_branches(512, 379, 7, 19, {3, 13}, least, factors)
    assert not {3, 13}.intersection(factors[512 - 379])


if __name__ == '__main__':
    main()
