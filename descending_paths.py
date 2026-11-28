"""Finite checks for descending factor paths. Run with Python 3."""
from collections import deque

from arch_experiments import prime_data


def graph(n, primes, least, factors):
    vertices = {p for p in primes if 2 < p < n - 1 and n % p}
    edges = {}
    terminals = set()
    for p in vertices:
        partner = n - p
        if least[partner] == partner:
            terminals.add(p)
            edges[p] = ()
        else:
            edges[p] = factors[partner]
            assert vertices.issuperset(edges[p])
    return edges, terminals


def distances(edges, starts):
    depth = {p: 0 for p in starts}
    queue = deque(depth)
    while queue:
        p = queue.popleft()
        for q in edges[p]:
            if q not in depth:
                depth[q] = depth[p] + 1
                queue.append(q)
    return depth


def main():
    least, factors, primes = prime_data(42682)
    cases = [(128, 19, 19), (1718, 19, 19), (1862, 23, 31),
             (1928, 19, 61), (2200, 7, 47), (6142, 11, 11)]
    for n, expected_start, expected_summand in cases:
        edges, terminals = graph(n, primes, least, factors)
        incoming = {p: [] for p in edges}
        for v, children in edges.items():
            for child in children:
                incoming[child].append(v)
        live = distances(incoming, terminals)
        assert (min(live), min(terminals)) == (expected_start, expected_summand)
        print(n, 'smallest successful start:', min(live), 'smallest summand:', min(terminals))
        if n == 1928:
            anchors = (3, 5, 7, 11, 13, 17)
            assert all(t not in live for t in anchors)
            for start in (449, 41):
                forward = distances(edges, [start])
                assert all(forward[t] <= 2 for t in anchors)
                assert bool(terminals.intersection(forward)) == (start == 41)
            for path in ((41, 37, 61), (19, 23, 127)):
                assert all(y in edges[x] for x, y in zip(path, path[1:]))
                assert path[-1] in terminals
                print('  successful path:', path, 'partner:', n - path[-1])

    n = 42682
    edges, terminals = graph(n, primes, least, factors)
    branches = {32561: (29, 349), 29: (13, 17), 349: (103, 137),
                13: (3, 11), 17: (5, 7), 103: (19, 83), 137: (67, 127)}
    assert factors[n - 32561] == (29, 349) and n - 32561 == 29 * 349
    frontier = {32561}
    used = set(frontier)
    for _ in range(3):
        children = set()
        for p in frontier:
            a, b = branches[p]
            assert a < b < p and a in edges[p] and b in edges[p]
            assert {a, b}.isdisjoint(used | children)
            children.update((a, b))
        assert len(children) == 2 * len(frontier)
        used.update(children)
        frontier = children
    assert len(used) == 15 and frontier.intersection(terminals) == {5}
    assert n - 5 == 42677
    print(n, 'descending binary tree:', sorted(used), 'successful leaf: 5 + 42677')


if __name__ == '__main__':
    main()

