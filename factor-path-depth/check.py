"""Exact checks for Factor-path depth in Goldbach factorization graphs (Python 3)."""
from collections import defaultdict
from math import isqrt


def sieve(limit):
    spf = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for multiple in range(p*p, limit + 1, p):
                if spf[multiple] == multiple:
                    spf[multiple] = p
    return spf


def graph(n, spf):
    parents = defaultdict(set)
    pairs = []
    for p in range(2, n-1):
        if spf[p] != p:
            continue
        m = n - p
        if spf[m] == m:
            if p <= m:
                pairs.append((p, m))
            continue
        while m > 1:
            q = spf[m]
            parents[q].add(p)
            while m % q == 0:
                m //= q
    return parents, pairs


def has_path(p, d, parents, seen):
    if d == 0:
        return True
    return any(has_path(q, d-1, parents, seen | {q}) for q in parents[p] - seen)


def verify_path(n, path, parents):
    t = path[0]
    assert parents[n-t] == set() and parents[path[-1]] == set()
    for child, parent in zip(path, path[1:]):
        assert parents[child] == {parent}


def candidate_paths(n, k, d, spf):
    # For all inner vertices the only possible eligible parent has multiplier k.
    for t in range(n//(k+2)+1, (n-1)//k+1):
        if spf[t] != t or spf[n-t] != n-t:
            continue
        path = [t]
        for _ in range(d):
            u = path[-1]
            if not k*u < n < (k+2)*u:
                break
            v = n-k*u
            if spf[v] != v or n % v == 0 or v in path:
                break
            path.append(v)
        if len(path) == d+1 and k*path[-1] > n:
            yield path


def check_forward_counts(n, spf):
    # Enumerate edges by trial division and simple paths in the opposite direction.
    primes = [p for p in range(2, n-1) if spf[p] == p]
    forward = {p: [q for q in primes if q < n-p and (n-p) % q == 0] for p in primes}
    observed = [set() for _ in range(4)]

    def visit(path):
        p = path[-1]
        depth = len(path) - 1
        if spf[n-p] == n-p:
            observed[depth].add(tuple(sorted((p, n-p))))
        elif depth < 3:
            for q in forward[p]:
                if q not in path:
                    visit(path + [q])

    for p in primes:
        visit([p])
    parents, pairs = graph(n, spf)
    for depth, endpoints in enumerate(observed):
        backward = {pair for pair in pairs if any(has_path(p, depth, parents, {p}) for p in pair)}
        assert endpoints == backward


def main():
    spf = sieve(210_000)
    for n in range(4, 402, 2):
        check_forward_counts(n, spf)
    reported = {6142: [69, 31, 22, 15], 10_000: [127, 62, 34, 21],
                100_000: [810, 301, 143, 83]}
    for n, expected in reported.items():
        parents, pairs = graph(n, spf)
        counts = [sum(any(has_path(p, d, parents, {p}) for p in pair) for pair in pairs)
                  for d in range(4)]
        assert counts == expected
        print(n, 'pair counts at depths 0 through 3:', counts)

    # Find witnesses on the common greedy cycle and on other least-prime classes.
    for k, d, initial, step in [(3, 3, 38, 30), (3, 4, 38, 30),
                                (5, 3, 12, 6), (7, 2, 30, 30)]:
        for n in range(initial, len(spf), step):
            if n % k == 0:
                continue
            for path in candidate_paths(n, k, d, spf):
                parents, _ = graph(n, spf)
                verify_path(n, path, parents)
                if k == 3:
                    assert spf[n-3] == 5 and spf[n-5] == 3
                print('k, d, N, root-to-pair path, partner:', k, d, n, path[::-1], n-path[0])
                break
            else:
                continue
            break
        else:
            raise AssertionError('missing finite witness')


if __name__ == '__main__':
    main()
