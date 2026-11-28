"""Check the small-label escape examples and the integer packing inequalities."""
from itertools import combinations
from math import comb, prod

from arch_experiments import prime_data
from descending_paths import distances, graph


def prime_powers(n, least):
    """Return the full power of each distinct prime in n."""
    powers = {}
    while n > 1:
        q = least[n]
        powers[q] = powers.get(q, 1) * q
        n //= q
    return powers


def check_assignment(n, rows, least):
    width = max(2, max(rows) - min(rows))
    powers = {p: prime_powers(n - p, least) for p in rows}
    bases = set().union(*(row.keys() for row in powers.values()))
    owners = {q: max(rows, key=lambda p: powers[p].get(q, 0)) for q in bases}
    for p in rows:
        retained = [power for q, power in powers[p].items() if owners[q] != p]
        assert all(power <= width for power in retained)
        assert prod(abs(p - v) for v in rows if v != p) % prod(retained) == 0
    triples = {q for q in bases if q**3 > width and q**2 <= width}
    pairs = {q for q in bases if q**2 > width and q**3 <= width**2}
    for band, k in ((triples, 3), (pairs, 2)):
        hits = sum(comb(len(band.intersection(row)), k) for row in powers.values())
        assert hits <= comb(len(band), k)
    for q in bases:
        extra_rows = sum(q in row for row in powers.values()) - 1
        assert extra_rows <= width // q


def main():
    least, factors, primes = prime_data(15298)
    cases = [(128, 8, (3, 5, 41)), (1718, 28, (3, 5, 571)),
             (1862, 21, (3, 11, 617, 5, 619)), (1928, 14, (3, 5, 641)),
             (2200, 2, (3, 13)), (6142, 10, (3, 877))]
    for n, count, path in cases:
        edges, terminals = graph(n, primes, least, factors)
        depth = distances(edges, [3])
        assert terminals.isdisjoint(depth) and len(depth) == count
        assert all(y in edges[x] for x, y in zip(path, path[1:]))
        assert max(depth) == path[-1] and depth[path[-1]] == len(path) - 1
        check_assignment(n, tuple(depth), least)
        print(n, 'closed set size:', count, 'shortest path to largest prime:', path)

    assert 6142 - 3 == 7 * 877 and 6142 - 877 == 3**4 * 5 * 13
    assert 6142 == 11 + 6131 and least[6131] == 6131
    assert 248 - 5 == 3**5 and 248 - 3 == 5 * 7**2 and least[248 - 7] == 241
    edges, terminals = graph(15298, primes, least, factors)
    for s, q, t in ((3, 23, 5), (5, 373, 3), (3, 19, 11), (5, 41, 11)):
        assert q in edges[s] and t in edges[q]
    assert 11 in terminals and 15298 - 11 == 15287
    count = 0
    for n in range(30, 302, 2):
        # These include nonprime rows: the packing statement holds for integers.
        for rows in combinations((1, 2, 3, 5, 7, 11, 12, 15), 4):
            check_assignment(n, rows, least)
            count += 1
    print('Verified repeated powers and tuple bounds for', count, 'sets of four inputs.')


if __name__ == '__main__':
    main()

