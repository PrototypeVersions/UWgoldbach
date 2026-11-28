"""Check the reflected counting inequality and two backward prime chains."""
from math import isqrt, log


def least_factors(limit):
    least = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if least[p] == p:
            for n in range(p * p, limit + 1, p):
                if least[n] == n:
                    least[n] = p
    return least


def endpoint_weights(x, least):
    """Twice the weight, using exact integer comparisons at both cutoffs."""
    weights = {}
    for n in range(x, 2 * x + 1):
        if least[n] ** 25 < x ** 6:
            continue
        m, count = n, 0
        while m > 1 and least[m] ** 3 < x:
            count += 1
            m //= least[m]
        weights[n] = max(0, 2 - count)
    return weights


def check_block(x, least):
    weights = endpoint_weights(x, least)
    mass = [0] * (4 * x + 1)
    prime_side = mass.copy()
    prime_pairs = mass.copy()
    composite_pairs = mass.copy()
    for a, u in weights.items():
        for b, v in weights.items():
            n = a + b
            mass[n] += u * v
            if a == least[a]:
                prime_side[n] += 2 * v
                prime_pairs[n] += int(b == least[b])
            elif b != least[b]:
                composite_pairs[n] += u * v
    primes = sum(a == least[a] for a in weights)
    composite_mass = sum(w for a, w in weights.items() if a != least[a])
    margin = [2 * side - total for side, total in zip(prime_side, mass)]
    assert all(value == 4 * g - c for value, g, c in
               zip(margin, prime_pairs, composite_pairs))
    assert sum(margin) == (2 * primes) ** 2 - composite_mass ** 2
    central = range((5 * x + 1) // 2, 7 * x // 2 + 1)
    misses = [n for n in central if n % 2 == 0 and prime_pairs[n] and margin[n] <= 0]
    print(f'X={x}, primes={primes}, twice composite mass={composite_mass}, '
          f'central arches with a pair and nonpositive margin={len(misses)}')
    if misses:
        n = min(misses, key=lambda s: margin[s])
        print(f'  N={n}, ordered prime pairs={prime_pairs[n]}, '
              f'four times composite-pair weight={composite_pairs[n]}')


def main():
    least = least_factors(20000)
    for x in (100, 1000, 3000, 10000):
        check_block(x, least)
    x, n = 1000, 3344
    weights = endpoint_weights(x, least)
    for modulus in (7, 11):
        groups = {}
        for a, w in weights.items():
            b = n - a
            if b not in weights:
                continue
            key = tuple(sorted({a % modulus, b % modulus}))
            total, side = groups.get(key, (0, 0))
            groups[key] = (total + w * weights[b], side + 2 * weights[b] * int(a == least[a]))
        margins = {key: 2 * side - total for key, (total, side) in groups.items()}
        assert sum(margins.values()) == -16
        if modulus == 7:
            assert margins[1, 4] == 8
        else:
            bound = max(total for total, side in groups.values())
            moment = sum(d * (d + bound) for d in margins.values())
            assert moment == 16 * 6
        print(f'N={n}, modulus={modulus}, largest class margin={max(margins.values())/4:g}')
    for n, chain in [(170, [83, 29, 47, 41, 43]), (770, [71, 233, 179, 197, 191, 193])]:
        assert all(least[p] == p for p in chain + [n - chain[-1]])
        assert all(n - p == 3 * q for p, q in zip(chain, chain[1:]))
        print(f'N={n}, chain={chain}, final partner={n-chain[-1]}')
    a, b = 6 / 25, 1 / 3
    steps = 10000
    integral = 0.0
    for j in range(steps):
        t = a + (j + 0.5) * (b - a) / steps
        integral += log(2 - 3 * t) / (t * (1 - t))
    semi = 0.5 * log(2 * (1 - a) / a)
    c = semi + 0.5 * integral * (b - a) / steps
    upper = semi + 0.5 * log(2 - 3 * a) * log((1 - a) / (2 * a))
    print(f'Composite coefficient {c:.8f}, explicit upper bound {upper:.8f}, '
          f'normalized average margin {1-c*c:.8f}')


if __name__ == '__main__':
    main()
