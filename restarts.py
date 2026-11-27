"""Continue a smallest-factor-first search from unvisited primes on the arch."""
import argparse
from bisect import bisect_left, bisect_right
from math import isqrt

from arch_experiments import prime_data
from backtracking import backtrack


def restart_candidates(n, primes, order):
    mid = n // 2
    if order == 'left':
        yield from primes[bisect_right(primes, 2):bisect_left(primes, mid)]
        return
    left = bisect_left(primes, mid) - 1
    right = bisect_right(primes, mid)
    end = bisect_left(primes, n - 1)
    while right < end or (order == 'both' and left >= 1):
        if order == 'both' and left >= 1 and (right >= end or mid - primes[left] < primes[right] - mid):
            yield primes[left]
            left -= 1
        else:
            yield primes[right]
            right += 1


def search(n, primes, factors, least, *, order='right', fresh=False):
    """Try the original seed, new seeds in the specified order, then the diagonal."""
    if n < 4 or n % 2 or order not in ('right', 'left', 'both'):
        raise ValueError('Use an even target >= 4 and a supported order.')
    if n in (4, 6):
        return (n // 2, n // 2), []
    start = next(p for p in primes if n % p)
    pair, seen = backtrack(n, start, factors, least)
    starts = []
    if pair:
        return pair, starts
    for q in restart_candidates(n, primes, order):
        if q in seen or n % q == 0:
            continue
        if fresh and any(r in seen for r in factors[n - q]):
            continue
        starts.append(q)
        pair, _ = backtrack(n, q, factors, least, visited=seen)
        if pair:
            return pair, starts
    mid = n // 2
    return ((mid, mid) if least[mid] == mid else None), starts


def audit(primes, factors, least):
    for n in (128, 1718, 1862, 1928, 2200, 6142):
        _, closed = backtrack(n, 3, factors, least)
        pair, starts = search(n, primes, factors, least)
        fresh_pair, fresh_starts = search(n, primes, factors, least, fresh=True)
        region = list(restart_candidates(n, primes, 'right'))
        by_seed = {q: backtrack(n, q, factors, least, visited=closed.copy())[0] for q in region}
        assert pair and fresh_pair and starts and fresh_starts
        assert by_seed[starts[-1]] == pair
        print(f'N={n}, first right={starts[0]}, partner={n-starts[0]}, '
              f'pair={pair}, fresh starts={fresh_starts}, fresh pair={fresh_pair}, '
              f'successful right starts={sum(pair is not None for pair in by_seed.values())}/{len(region)}')
    for n in range(4, 2001, 2):
        expect = any(least[n - p] == n - p for p in primes if p <= n // 2)
        for order in ('left', 'right', 'both'):
            for fresh in (False, True):
                pair, starts = search(n, primes, factors, least, order=order, fresh=fresh)
                assert bool(pair) == expect
                if pair:
                    assert sum(pair) == n and all(least[q] == q for q in pair)
                if fresh and order == 'right':
                    small = [p for p in primes if 2 < p <= isqrt((n - 1) // 2) and n % p]
                    assert len(starts) <= len(small) + 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=int, nargs='?', default=1718)
    parser.add_argument('--order', choices=('left', 'right', 'both'), default='right')
    parser.add_argument('--fresh', action='store_true', help='only restart when every partner factor is new')
    parser.add_argument('--audit', action='store_true', help='compare orders and check the six exhausted arches')
    args = parser.parse_args()
    if args.target < 4 or args.target % 2:
        parser.error('target must be even and at least 4')
    limit = max(args.target, 6142) if args.audit else args.target
    least, factors, primes = prime_data(limit)
    if args.audit:
        audit(primes, factors, least)
    pair, starts = search(args.target, primes, factors, least, order=args.order, fresh=args.fresh)
    print(f'N={args.target}, pair={pair}, restart primes={starts}')


if __name__ == '__main__':
    main()
