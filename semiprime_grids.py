"""Exact finite checks for the semiprime-grid reductio. Uses Python 3."""
from itertools import combinations
from math import isqrt

from arch_experiments import prime_data
from backtracking import backtrack
from simultaneous_escape import failed_sets


def dead_edges(n, dead, factors):
    neighbors = {v: set() for v in dead}
    for p in dead:
        children = factors[n-p]
        if len(children) != 2:
            continue
        a, b = children
        if a*b == n-p:
            neighbors[a].add(b)
            neighbors[b].add(a)
    return neighbors


def complete_grid(neighbors, size):
    candidates = sorted(v for v, adjacent in neighbors.items() if len(adjacent) >= size)
    for side in combinations(candidates, size):
        common = set.intersection(*(neighbors[v] for v in side))
        if len(common) >= size:
            return side, tuple(sorted(common)[:size])
    return None


def check_delay(n, rows, columns, least, factors):
    next_primes = set()
    for p in [*rows, *columns]:
        assert least[p] == p and n-p > least[n-p]
        next_primes.update(factors[n-p])
    for q in next_primes:
        assert least[n-q] < n-q
    for a in rows:
        for b in columns:
            p = n-a*b
            assert least[p] == p and p > n//2 and set(factors[n-p]) == {a,b}
    return {p: backtrack(n, p, factors, least)[0] for p in (n-a*b for a in rows for b in columns)}


def main():
    least, factors, primes = prime_data(6142)
    cases = [(128, 1), (1718, 2), (1862, 2), (1928, 2), (2200, 1), (6142, 2)]
    for n, expected in cases:
        _, _, dead = failed_sets(n, least, factors, primes)
        neighbors = dead_edges(n, dead, factors)
        # Independent construction by multiplication, permitting both orientations.
        for a in dead:
            assert neighbors[a] == {b for b in dead if a != b and n-a*b in dead}
        grid = complete_grid(neighbors, expected)
        assert grid and not complete_grid(neighbors, expected+1)
        print(n, 'largest balanced dead grid:', expected, 'example:', grid)

    outcomes = check_delay(1718, (3, 5), (53, 137), least, factors)
    assert outcomes == {1559: None, 1307: None, 1453: None, 1033: None}
    assert all(least[x] == x for x in (601, 1117)) and 601+1117 == 1718
    print('1718, all four starts fail completely:', outcomes)
    outcomes = check_delay(1178, (5, 11), (17, 29), least, factors)
    assert least[1178-3] == 5 and least[1178-5] == 3
    assert all(pair and sum(pair) == 1178 for pair in outcomes.values())
    print('1178, all four starts succeed after the two-step test fails:', outcomes)

    n, a = 3484, 3
    boundary = isqrt(n)
    columns = [b for b in primes if a*b < n-boundary and least[n-a*b] == n-a*b]
    trials = [q for q in primes if q <= isqrt(n-a)]
    missed = [q for q in trials if all((b-1) % q for b in columns)]
    assert len(columns) == 77 and len(trials) == 17 and missed == [59]
    assert n-a == 59**2
    assert n-59 == 5**2 * 137 and least[137] == 137
    assert n-137 == 3347 and least[3347] == 3347
    print('3484, seed 3:', len(columns), 'columns,', len(trials), 'trial primes, missed:', missed)
    print('3484, following the missed divisor gives 3 -> 59 -> 137, then 137 + 3347.')


if __name__ == '__main__':
    main()
