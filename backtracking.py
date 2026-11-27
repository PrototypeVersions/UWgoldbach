"""Compare two ordinary factor walks. Neither algorithm switches arch rows."""
import argparse
from collections import Counter

from arch_experiments import prime_data, trapped_closure


def least_walk(n, start, least):
    p = start
    visited = set()
    while p not in visited:
        visited.add(p)
        m = n - p
        if least[m] == m:
            return True
        p = least[m]
    return False


def backtrack(n, start, factors, least, width=None, *, visited=None):
    """Left-to-right depth-first traversal, with each prime expanded only once."""
    pending = [start]
    if visited is None:
        visited = set()
    while pending:
        p = pending.pop()
        if p in visited:
            continue
        visited.add(p)
        m = n - p
        if least[m] == m:
            return (p, m), visited
        children = factors[m] if width is None else factors[m][:width]
        pending.extend(reversed(children))
    return None, visited


def triple_restart(n, closed, factors, least):
    """Try one N-3p factor, followed by ordinary backtracking."""
    for p in sorted(closed):
        m = n - 3 * p
        if m < 3 or least[m] == m:
            continue
        for q in factors[m]:
            if q in closed or n % q == 0:
                continue
            pair, _ = backtrack(n, q, factors, least)
            if pair:
                return p, m, q, pair
    return None


def first_branches(n, factors, least):
    return [p for p in factors[n - 3] if least[n - p] == n - p]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=1_000_000)
    args = parser.parse_args()
    if args.limit < 8:
        parser.error('limit must be at least 8')
    least, factors, primes = prime_data(args.limit)
    counts = Counter()
    failures = {}
    min_width = Counter()
    first_at_width = {}
    first_rescue = None
    maximum = (0, 0)
    for n in range(8, args.limit + 1, 2):
        start = next(p for p in primes if n % p)
        deterministic = least_walk(n, start, least)
        pair, seen = backtrack(n, start, factors, least)
        if n <= 2000:
            closure = trapped_closure(n, start, factors, least)
            assert (closure is None) == (pair is not None)
            if pair is None:
                assert closure == seen
        if pair is None:
            assert not deterministic
            assert all(least[n - p] < n - p and set(factors[n - p]) <= seen for p in seen)
            failures[n] = sorted(seen)
            counts['exhausted'] += 1
        else:
            assert sum(pair) == n and all(least[t] == t for t in pair)
            if deterministic:
                counts['least_success'] += 1
            else:
                width = 2
                while not backtrack(n, start, factors, least, width)[0]:
                    width += 1
                min_width[width] += 1
                first_at_width.setdefault(width, n)
                counts['rescued'] += 1
                if first_rescue is None:
                    first_rescue = n, start, pair, sorted(seen)
        if len(seen) > maximum[0]:
            maximum = len(seen), n
        if n > 8 and n % 30 == 8:
            assert not deterministic
            counts['cycle_family'] += 1
            eligible = first_branches(n, factors, least)
            if eligible:
                assert pair is not None and all(p > 5 and p % 30 in (1, 7, 19) for p in eligible)
                counts['direct_root_rescue'] += 1
                counts['two_or_more_winners'] += len(eligible) >= 2
            elif pair:
                counts['deeper_rescue'] += 1
            else:
                counts['cycle_family_exhausted'] += 1
    print('Counts:', dict(counts))
    print('Minimum widths among rescues:', dict(sorted(min_width.items())))
    print('First at each increased width:', dict(sorted(first_at_width.items())))
    print('First rescue (target, start, pair, examined primes):', first_rescue)
    print('Greatest number of examined primes, first target:', maximum)
    print('Exhausted starts (target, closure size):', [(n, len(s)) for n, s in failures.items()])

    for n, closed in failures.items():
        result = triple_restart(n, set(closed), factors, least)
        print(f'N={n} after one N-3p move: {result}')


if __name__ == '__main__':
    main()
