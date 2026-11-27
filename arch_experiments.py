"""Reproduce the finite examples in the research notes with Python 3."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter, deque
from math import gcd, isqrt


def prime_data(limit):
    least = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if least[p] == p:
            for multiple in range(p * p, limit + 1, p):
                if least[multiple] == multiple:
                    least[multiple] = p
    factors = [()] * (limit + 1)
    for number in range(2, limit + 1):
        p = least[number]
        quotient = number // p
        factors[number] = factors[quotient]
        if quotient % p:
            factors[number] = (p,) + factors[number]
    primes = [p for p in range(2, limit + 1) if least[p] == p]
    return least, factors, primes


def trapped_closure(n, start, factors, least):
    """All reachable prime factors, or None if a prime complement is reached."""
    reachable = set()
    todo = [start]
    while todo:
        p = todo.pop()
        if p in reachable:
            continue
        reachable.add(p)
        m = n - p
        if least[m] == m:
            return None
        todo.extend(factors[m])
    return reachable


def smallest_trap(n, primes, factors, least):
    smallest = None
    for p in primes[1:bisect_right(primes, n // 2)]:
        if n % p:
            closure = trapped_closure(n, p, factors, least)
            if closure and (smallest is None or len(closure) < len(smallest)):
                smallest = closure
    return smallest


def switch_rows(n, p, anchor=3):
    """Odd multiples of anchor*p in (n+1, 2n-1) that are coprime to n."""
    assert gcd(n, anchor * p) == 1 and p != anchor
    stride = anchor * p
    k = (n + 1) // stride + 1
    if k % 2 == 0:
        k += 1
    for t in range(k * stride, 2 * n - 1, 2 * stride):
        if gcd(t, n) == 1:
            yield t, t - n, 2 * n - t


def switch_from_trap(n, trap, least):
    for p in sorted(trap - {3}):
        for t, x, y in switch_rows(n, p):
            if least[x] == x and least[y] == y:
                return p, t, x, y
    return None


def switch_depth(n, least, anchor=3):
    """Shortest successful chain using the least factor of each composite endpoint."""
    if least[n - anchor] == n - anchor:
        return 0
    first = least[n - anchor]
    seen = {first}
    waiting = deque([(first, 1)])
    while waiting:
        p, depth = waiting.popleft()
        for _, x, y in switch_rows(n, p, anchor):
            if least[x] == x and least[y] == y:
                return depth
            for m in (x, y):
                q = least[m]
                if q < m and q not in seen:
                    seen.add(q)
                    waiting.append((q, depth + 1))
    return None


def central_packing(n, primes, factors, least):
    # Factor sets implement gcd tests against previous right endpoints.
    # The selection rule never tests whether the current right endpoint is prime.
    used = set()
    retained = []
    exact = 0
    for p in primes[bisect_right(primes, n // 3):bisect_left(primes, n // 2)]:
        if p == 2:
            continue
        m = n - p
        if used.isdisjoint(factors[m]):
            retained.append(p)
            used.update(factors[m])
        exact += least[m] == m  # Used only to audit the resulting lower bound.
    cutoff = isqrt((2 * n - 1) // 3)
    capacity = sum(n % q != 0 for q in primes[1:bisect_right(primes, cutoff)])
    assert len(retained) - capacity <= exact
    return retained, capacity, exact


def reachability_probe():
    targets = (10000, 50000, 100000, 100002, 510510)
    least, _, primes = prime_data(max(targets))
    for n in targets:
        eligible = [p for p in primes[:bisect_right(primes, isqrt(n))] if n % p]
        b, a = eligible[:2]
        start = eligible[-1]
        def successors(r):
            return {least[m] for _, x, y in switch_rows(n, r, b)
                    for m in (x, y) if least[m] < m}
        target_primes = {p for p in eligible if p != b and 3 * p * p <= 2 * n}
        missing = target_primes - (successors(a) | {a})
        print(f'reachability N={n}: anchor={b}, intermediary={a}, start={start}, '
              f'first_edge={a in successors(start)}, '
              f'targets={len(target_primes)}, missing_second_edges={len(missing)}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=20000,
                        help='scan all even targets from 4 through this value')
    parser.add_argument('--probe', action='store_true',
                        help='also check direct edges used in the asymptotic theorem')
    args = parser.parse_args()
    if args.limit < 4:
        parser.error('limit must be at least 4')
    least, factors, primes = prime_data(max(args.limit, 6142))

    for n in (128, 1718, 1862, 1928, 2200, 6142):
        trap = smallest_trap(n, primes, factors, least)
        assert trap and all(set(factors[n - p]) <= trap and least[n - p] < n - p
                            for p in trap)
        print(f'trap N={n} size={len(trap)} switch={switch_from_trap(n, trap, least)}')
        if n == 128:
            print('  members:', sorted(trap))
            assert trapped_closure(n, 3, factors, least) == trap

    offsets = list(range(3, 16, 2))
    assert [p for p in offsets if least[p] == p] == [3, 5, 7, 11, 13]
    assert [p for p in offsets if least[98 - p] == 98 - p] == [9, 15]
    print('N=98 opposite endpoints:', [98 - p for p in offsets])

    assert switch_depth(326, least) == 2
    depths = Counter()
    dead_ends = []
    example_at_depth = {}
    for n in range(8, args.limit + 1, 2):
        if n % 3:
            depth = switch_depth(n, least)
            depths[depth] += 1
            example_at_depth.setdefault(depth, n)
            if depth is None:
                dead_ends.append(n)
    print('Switch depths (None means exhausted):', dict(depths))
    print('First at each depth:', example_at_depth)
    print('Exhausted:', dead_ends)

    all_depths = Counter()
    all_failures = []
    for n in range(8, args.limit + 1, 2):
        anchor = next(p for p in primes if n % p)
        depth = switch_depth(n, least, anchor)
        all_depths[depth] += 1
        if depth is None:
            all_failures.append(n)
    print('Variable-anchor depths:', dict(all_depths))
    print('Variable-anchor exhausted:', all_failures)

    missed = []
    for n in range(4, args.limit + 1, 2):
        packed, capacity, exact = central_packing(n, primes, factors, least)
        if len(packed) <= capacity:
            missed.append(n)
        if n in (100, 1000, 10000, args.limit):
            print(f'packing N={n}: size={len(packed)}, capacity={capacity}, '
                  f'certified_lower_bound={max(0, len(packed) - capacity)}, '
                  f'actual_central_pairs={exact}')
        if n <= 1000:
            # Independent direct check on the selected VPA products.
            values = [p * (n - p) for p in packed]
            assert all(gcd(a, b) == 1 for i, a in enumerate(values) for b in values[:i])

    total = args.limit // 2 - 1
    print(f'Certified by the packing inequality: {total - len(missed)} of {total}')
    print('Inconclusive even targets:', missed)
    if args.probe:
        reachability_probe()


if __name__ == '__main__':
    main()
