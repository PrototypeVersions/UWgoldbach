"""Check the September rule at the seed and audit the four-prime restriction."""
import argparse
from collections import Counter
from math import gcd

from arch_experiments import prime_data, switch_depth, switch_rows


def seed_result(n, anchor, least):
    partner = n - anchor
    state = least[partner]
    if state == partner:
        return 'seed'
    for _, x, y in switch_rows(n, state, anchor):
        if least[x] == x and least[y] == y:
            return 'one'
    return 'later'


def audit_hidden(n, least, factors):
    """Count distinct pairs p<q, p>3, and those missed by the divisor criterion."""
    assert n % 3 and n % 2 == 0
    ordinary = hidden = 0
    for p in range(5, n // 2 + 1, 2):
        q = n - p
        if p == q or least[p] != p or least[q] != q:
            continue
        ordinary += 1
        u, v = (n + p) // 3, (n + q) // 3
        assert p + v == 2 * u and u + q == 2 * v
        witnesses = {r for m in (u, v) for r in factors[m]
                     if r != 3 and 3 * r * r <= 2 * n}
        for r in witnesses:
            assert gcd(r, 3 * n) == 1
            assert any(t % (3 * r) == 0 and gcd(t, n) == 1 for t in (n + p, n + q))
        if witnesses:
            continue
        hidden += 1
        if v % 3 == 0:
            u, v = v, u
        s, power = u, 1
        while s % 3 == 0:
            s //= 3
            power *= 3
        assert s == 1 or (least[s] == s and 3 * s * s > 2 * n)
        assert least[v] == v and 3 * v * v > 2 * n
        assert {3 * power * s - n, 2 * n - 3 * power * s} == {p, q}
        if n % 5 and 75 <= 2 * n and min(p, q) > 5:
            assert (q - p) % 5 == 0
    return ordinary, hidden



def audit_list_escape(limit, least, factors):
    """Verify every qualifying squarefree list product through the stated limit."""
    checked = 0
    for n in range(16, limit + 1, 2):
        if gcd(n, 15) != 1:
            continue
        for modulus in range(15, n // 3 + 1, 15):
            if gcd(modulus, n) != 1 or any(modulus % (r * r) == 0 for r in factors[modulus]):
                continue
            power = 3
            while power * modulus <= n + 1 and (5 * power // 3) * modulus <= n + 1:
                power *= 3
            cofactor = power if power * modulus > n + 1 else 5 * power // 3
            t = modulus * cofactor
            x, y = t - n, 2 * n - t
            assert n + 1 < t < 2 * n - 1 and gcd(t, n) == 1
            assert gcd(x * y, modulus) == 1
            if least[x] != x:
                assert least[x] not in factors[modulus]
            if least[y] != y:
                assert least[y] not in factors[modulus]
            checked += 1
    return checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=1_000_000)
    args = parser.parse_args()
    if args.limit < 8:
        parser.error('limit must be at least 8')
    least, factors, primes = prime_data(args.limit)
    start = 8
    for end in sorted({k for k in (10_000, 50_000, 100_000, args.limit) if k <= args.limit}):
        counts = Counter()
        exhausted = []
        for n in range(start, end + 1, 2):
            b = next(prime for prime in primes if n % prime)
            result = seed_result(n, b, least)
            counts[result] += 1
            if result == 'later':
                depth = switch_depth(n, least, b)
                assert depth is None or depth >= 2
                if depth is None:
                    exhausted.append(n)
                else:
                    counts[depth] += 1
        print(f'{start}..{end}: seed={counts["seed"]}, one={counts["one"]}, '
              f'later_or_exhausted={counts["later"]}, later_depths='
              f'{dict((k, v) for k, v in counts.items() if isinstance(k, int))}, '
              f'exhausted={exhausted}')
        start = end + 2
    audited = [n for n in range(8, min(2000, args.limit) + 1, 2) if n % 3]
    for n in audited:
        audit_hidden(n, least, factors)
    print(f'Checked the arithmetic restrictions on every ordinary pair in {len(audited)} small arches.')
    checked = audit_list_escape(min(2000, args.limit), least, factors)
    print(f'Checked {checked} target and list-product combinations for the direct escape lemma.')
    for n in (10_000, 100_000, 1_000_000):
        if n <= args.limit:
            ordinary, hidden = audit_hidden(n, least, factors)
            print(f'N={n}: ordinary_pairs={ordinary}, lacking_small_divisor={hidden}')


if __name__ == '__main__':
    main()
