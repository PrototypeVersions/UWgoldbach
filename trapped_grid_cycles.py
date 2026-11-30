"""Exact full-backtracking test for intervals of even arches, using small-prime cycles."""
import argparse
from math import isqrt, prod


def small_primes(limit):
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p) // p + 1)
    return [p for p in range(3, limit + 1, 2) if sieve[p]]


class FactorTable:
    """Sieve only the partners of small states in the interval. Trial-divide elsewhere."""

    def __init__(self, low, high):
        self.primes = small_primes(isqrt(high))
        self.low = max(3, low - isqrt(high))
        self.low += (self.low % 2 == 0)
        self.least = [0] * ((high - self.low) // 2 + 1)
        self.high = high
        for p in self.primes:
            first = max(p*p, ((self.low+p-1)//p)*p)
            if first % 2 == 0:
                first += p
            for i in range((first-self.low)//2, len(self.least), p):
                if self.least[i] == 0:
                    self.least[i] = p

    def factor(self, m):
        if self.low <= m <= self.high:
            return self.least[(m-self.low)//2] or m
        for p in self.primes:
            if p*p > m:
                break
            if m % p == 0:
                return p
        return m

    def choices(self, m):
        while m > 1:
            p = self.factor(m)
            yield p
            while m % p == 0:
                m //= p


def reaches_pair(n, start, table):
    seen = set()
    todo = [start]
    while todo:
        p = todo.pop()
        if p in seen:
            continue
        seen.add(p)
        m = n-p
        if table.factor(m) == m:
            return True
        todo.extend(table.choices(m))
    return False


def classify_cycles(n, table):
    bound = isqrt(n)
    state = bytearray(bound+1)
    live = []
    dead = []
    for p in table.primes:
        if p > bound:
            break
        if state[p] or n % p == 0:
            continue
        path = []
        v = p
        while state[v] == 0:
            state[v] = 1
            path.append(v)
            m = n-v
            child = table.factor(m)
            if child == m:
                break
            v = child
        else:
            if state[v] == 1:
                cycle = tuple(path[path.index(v):])
                (live if reaches_pair(n, v, table) else dead).append(cycle)
        for v in path:
            state[v] = 2
    return live, dead


def controls():
    from itertools import combinations

    from arch_experiments import prime_data, trapped_closure
    from descending_paths import graph, distances
    from semiprime_grids import dead_edges, complete_grid

    exceptional = {128: 1, 1718: 2, 1862: 2, 1928: 2, 2200: 1, 6142: 2}
    max_dead_in_grid = {128: None, 1718: 3, 1862: None, 1928: None, 2200: 1, 6142: 3}
    cases = set(range(8, 2002, 2)).union(exceptional)
    table = FactorTable(8, 6142)
    least, factors, primes = prime_data(6142)
    for n in sorted(cases):
        edges, terminals = graph(n, primes, least, factors)
        reverse = {p: [] for p in edges}
        for p, children in edges.items():
            for q in children:
                reverse[q].append(p)
        dead = set(edges).difference(distances(reverse, terminals))
        live_cycles, dead_cycles = classify_cycles(n, table)
        assert bool(dead) == bool(dead_cycles)
        assert all(dead.isdisjoint(c) for c in live_cycles)
        assert all(dead.issuperset(c) for c in dead_cycles)
        if n % 3 == 1:
            for p, children in edges.items():
                m = n-p
                cofactor = m // least[m]
                if children and least[cofactor] == cofactor:
                    assert p == 3 or 3 in children or any(3 in edges[q] for q in children)
        if n in exceptional:
            neighbors = dead_edges(n, dead, factors)
            size = exceptional[n]
            assert complete_grid(neighbors, size) and not complete_grid(neighbors, size+1)
            # Include all eligible roots, even those that can reach a pair.
            all_neighbors = dead_edges(n, set(edges), factors)
            candidates = [v for v, adjacent in all_neighbors.items() if len(adjacent) >= 3]
            largest = None
            for rows in combinations(candidates, 3):
                common = set.intersection(*(all_neighbors[v] for v in rows))
                if len(common) >= 3:
                    count = len(dead.intersection(rows)) * min(3, len(dead.intersection(common)))
                    largest = count if largest is None else max(largest, count)
            assert largest == max_dead_in_grid[n]
        if n == 6142:
            core = trapped_closure(n, 3, factors, least)
            assert core == {3, 5, 7, 13, 17, 19, 157, 227, 409, 877}
            for a in (3, 5):
                for b in (1063, 1117):
                    p = n-a*b
                    assert edges[p] == (a, b) and p in dead
            assert {1693, 67}.isdisjoint(core)
            assert 1693 in edges[1063] and 67 in edges[1117]
            assert set(edges[67]) <= core
            cycle = (1693, 1483, 1553, 353, 827, 1063)
            cofactors = []
            for p, q in zip(cycle, cycle[1:] + cycle[:1]):
                assert set(edges[p]) - core == {q}
                assert (n-p) % (q*q) != 0
                cofactors.append((n-p)//q)
            assert cofactors == [3, 3, 13, 7, 5, 3]
            assert prod(cofactors) == 2*n+1
            assert 29 in terminals and 6113 in terminals
            merger = {3089, 43, 107, 71, 467}
            assert merger <= dead - core
            assert edges[3089] == (43, 71)
            assert 107 in edges[43] and 71 in edges[107] and 467 in edges[71]
            assert set(edges[467]) <= core

    n = 9058478
    table = FactorTable(n, n)
    rows, cols = [23, 233, 443], [863, 6113, 12413]
    closed = {3, 5, 23, 111833, 362339}
    def prime(v):
        return v > 1 and table.factor(v) == v
    assert prime(n-7)
    assert all(prime(v) for v in closed.union(rows, cols, {7}))
    for v in closed:
        assert not prime(n-v) and set(list(table.choices(n-v))[:2]) <= closed
    for v in rows + cols:
        assert list(table.choices(n-v))[:3] == [3, 5, 7]
    assert set(table.choices(n-863)) - closed == {7, 86263}
    for a in rows:
        for b in cols:
            p = n-a*b
            assert prime(p) and list(table.choices(n-p)) == [a, b]

    n = 25826780
    table = FactorTable(n, n)
    trees = {
        1549: (47, 163, 3, 29, 43, 139),
        2143: (251, 751, 19, 53, 157, 271),
        2917: (941, 2111, 13, 17, 409, 1619),
        3169: (773, 3037, 31, 137, 11, 37),
    }
    used = set(trees)
    for start, (a, b, aa, ab, ba, bb) in trees.items():
        for parent, children in ((start, (a, b)), (a, (aa, ab)), (b, (ba, bb))):
            assert prime(parent) and n % parent
            for child in children:
                assert prime(child) and child < parent and child not in used
                assert (n-parent) % child == 0 and child < n-parent
                used.add(child)
    assert len(used) == 28
    for a in (1549, 2143):
        for b in (2917, 3169):
            assert prime(n-a*b) and n % (n-a*b)
    leaves = set(used) - set(trees) - {q for tree in trees.values() for q in tree[:2]}
    assert {p for p in leaves if prime(n-p)} == {13, 157, 271, 409}
    print('All-vertex controls, grid maxima, trapped mergers, the nine-root '
          'width-two witness, and four disjoint binary trees passed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bounds', type=int, nargs='*', metavar='N')
    parser.add_argument('--controls', action='store_true')
    args = parser.parse_args()
    if args.controls:
        controls()
    if not args.bounds and args.controls:
        return
    if len(args.bounds) != 2:
        parser.error('provide two inclusive even endpoints, or --controls')
    low, high = args.bounds
    if low < 8 or high < low or low % 2 or high % 2:
        parser.error('both endpoints must be even and 8 <= low <= high')
    table = FactorTable(low, high)
    cycle_count = targets_with_cycles = targets_with_dead = 0
    for n in range(low, high+1, 2):
        live, dead = classify_cycles(n, table)
        cycle_count += len(live) + len(dead)
        targets_with_cycles += bool(live or dead)
        if dead:
            targets_with_dead += 1
            print('dead least-factor cycles', n, dead)
    print(f'{(high-low)//2+1} even targets from {low} through {high}, '
          f'{cycle_count} least-factor cycles on {targets_with_cycles} targets, '
          f'{targets_with_dead} targets with a fully dead vertex.')


if __name__ == '__main__':
    main()
