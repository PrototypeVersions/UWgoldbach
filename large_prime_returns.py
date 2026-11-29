"""Exact checks for repeated factors, small-to-large paths and uniform-degree traps."""
from arch_experiments import prime_data
from descending_paths import distances, graph


def check_path(n, path, edges, terminals):
    assert all(y in edges[x] for x, y in zip(path, path[1:]))
    assert terminals.isdisjoint(path[:-1])
    v = path[-1]
    partner = n - v
    A, B = 1, -1
    for j, x in enumerate(reversed(path)):
        assert x == A * n + B * partner
        assert A * B < 0 and 2 * abs(B) <= 3 * abs(A) <= 3 * abs(B)
        for a in (3, 5, 7):
            if a in edges and a != v:
                assert A * (n - a) + B * partner == x - A * a != 0
        if j + 1 < len(path):
            parent = path[-j-2]
            k, remainder = divmod(n - parent, x)
            assert remainder == 0 and k >= 3 and k % 2
            A, B = 1 - k * A, -k * B


def check_small_closures(n, primes, least, factors, omega):
    edges, terminals = graph(n, primes, least, factors)
    for seed in edges:
        degree = omega[n - seed]
        if degree < 2:
            continue
        visited = {seed}
        pending = [seed]
        while pending:
            p = pending.pop()
            if p in terminals or omega[n - p] != degree:
                break
            children = set(edges[p]) - visited
            visited.update(children)
            if len(visited) > 3:
                break
            pending.extend(children)
        else:
            raise AssertionError((n, seed, degree, sorted(visited)))


def main():
    least, factors, primes = prime_data(19688)
    cases = [(128, 5, 3, 3), (1718, 5, 23, 2), (1862, 4, 17, 2),
             (1928, 5, 9, 2), (2200, 2, 0, None), (6142, 4, 6, 2)]
    path_count = 0
    cutoff = 13
    for n, small_count, large_count, second_depth in cases:
        edges, terminals = graph(n, primes, least, factors)
        depth = distances(edges, [3])
        assert terminals.isdisjoint(depth)
        large_depths = sorted(d for p, d in depth.items() if p > cutoff)
        second = large_depths[1] if len(large_depths) > 1 else None
        assert (len(depth)-len(large_depths), len(large_depths), second) == (
            small_count, large_count, second_depth)
        print(n, 'at most 13:', small_count, 'above 13:', large_count, 'second depth:', second)
        paths = [(p,) for p in depth]
        for length in range(5):
            for path in paths:
                check_path(n, path, edges, terminals)
            path_count += len(paths)
            if length < 4:
                paths = [path + (q,) for path in paths for q in edges[path[-1]]]
        if n == 1718:
            check_path(n, (41, 43, 67, 127, 43), edges, terminals)
            assert n-41 == 3*13*43 and n-43 == 5**2*67
            assert n-67 == 13*127 and n-127 == 37*43 and 43**2 > n
            assert all(not terminals.intersection(distances(edges, [p])) for p in (41, 37))
            assert 19 in terminals and n-19 == 1699
        if n == 1862:
            assignment = [(3, 11, 617), (5, 619), (11, 617, 83), (13, 43)]
            for path in assignment:
                check_path(n, path, edges, terminals)
            assert len({path[-1] for path in assignment}) == 4
            direct = {q for path in assignment for q in edges[path[0]] if q > cutoff}
            assert direct == {43, 617, 619}
        if n == 2200:
            assert edges[3] == (13,) and edges[13] == (3,)
    print('Verified reverse identities on', path_count, 'walks of lengths zero through four.')
    assert 19688 == 3**9 + 5 and factors[19688 - 3] == (5, 31, 127)
    assert 19688 - 31 == 11 * 1787 and factors[19688 - 31] == (11, 1787)
    n, c = 4042, 2
    for p, q in ((3, 577), (5, 367)):
        assert least[p] == p and least[q] == q and n - p == (1 + c*p)*q
        assert (1 + c*p)*(1 + c*q) == 1 + c*n
        assert set(factors[n-q]) <= {3, 5, 7, 11}
    assert n-577 == 3**2*5*7*11 and n-367 == 3*5**2*7**2

    omega = [0] * 1001
    for value in range(2, len(omega)):
        omega[value] = 1 + omega[value // least[value]]
    for n in range(8, 1001, 2):
        check_small_closures(n, primes, least, factors, omega)
    print('No closed search with at most three vertices and common degree through 1000.')


if __name__ == '__main__':
    main()

