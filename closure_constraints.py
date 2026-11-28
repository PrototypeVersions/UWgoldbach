"""Audit the restart and exponent-matrix claims in closure_constraints.md."""
from fractions import Fraction
from math import gcd, lcm, prod

from arch_experiments import prime_data
from backtracking import backtrack


def exponent_matrix(n, labels, least):
    index = {p: j for j, p in enumerate(labels)}
    rows = []
    for i, p in enumerate(labels):
        partner = n - p
        assert 1 < least[partner] < partner and gcd(p, n) == 1
        row = [0] * len(labels)
        row[i] = -1
        while partner > 1:
            q = least[partner]
            row[index[q]] += 1
            partner //= q
        rows.append(row)
    return rows


def determinant_and_left_relations(rows):
    """Row-reduce the transpose over Q and return a primitive vector per free column."""
    a = [list(map(Fraction, column)) for column in zip(*rows)]
    size = len(a)
    pivots = []
    determinant = Fraction(1)
    for j in range(size):
        i = len(pivots)
        pivot = next((r for r in range(i, size) if a[r][j]), None)
        if pivot is None:
            continue
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            determinant *= -1
        factor = a[i][j]
        determinant *= factor
        a[i] = [x / factor for x in a[i]]
        for r in range(size):
            if r != i and a[r][j]:
                scale = a[r][j]
                a[r] = [x - scale * y for x, y in zip(a[r], a[i])]
        pivots.append(j)
    relations = []
    for j in range(size):
        if j in pivots:
            continue
        v = [Fraction(0)] * size
        v[j] = Fraction(1)
        for i, column in enumerate(pivots):
            v[column] = -a[i][j]
        denominator = lcm(*(x.denominator for x in v))
        relations.append([int(x * denominator) for x in v])
    return (int(determinant) if len(pivots) == size else 0), relations


def subgroup(n, labels):
    group = {1}
    for p in labels:
        if p in group:
            continue
        smaller = group.copy()
        power = p % n
        while power not in smaller:
            group.update(x * power % n for x in smaller)
            power = power * p % n
    return group


def subgroup_restarts(n, closed, factors, least):
    """Yield least-outside restarts until a pair is found or the subgroup is full."""
    visited = set(closed)
    while True:
        group = subgroup(n, visited)
        r = next((a for a in range(3, n // 2, 2)
                  if gcd(a, n) == 1 and a not in group), None)
        if r is None:
            return
        children = [q for q in factors[n - r] if q not in group]
        assert children and min(children) > r
        pair, visited = backtrack(n, r, factors, least, visited=visited)
        yield r, children, pair
        if pair is not None:
            return
        assert len(subgroup(n, visited)) >= 2 * len(group)


def check_relation(n, labels, rows, v):
    assert all(sum(a * b for a, b in zip(v, col)) == 0 for col in zip(*rows))
    terms = [(p, a) for p, a in zip(labels, v) if a]
    assert sum(v) % 2 == 0
    assert prod(Fraction(n - p, p) ** a for p, a in terms) == 1
    for d in range(1, len(terms) + 1):
        moment = sum(Fraction(a, p ** d) for p, a in terms)
        if moment:
            assert moment.numerator % n == 0
            return
    raise AssertionError("distinct reciprocals give an invertible Vandermonde matrix")


def main():
    cases = [128, 1718, 1862, 1928, 2200, 6142]
    least, factors, primes = prime_data(max(cases))
    exceptions = [n for n in range(8, max(cases) + 1, 2)
                  if max(factors[n - 3] + factors[n - 5]) <= 5]
    assert exceptions == [8, 30]
    assert [b for b in range(6) if pow(5, b, 9) == 2] == [5]
    assert pow(5, 5, 7) == 3
    assert [a for a in range(6) if pow(3, a, 7) == 1] == [0]
    assert [b for b in range(54) if pow(5, b, 81) == 79] == [20]
    assert pow(5, 54, 81) == 1
    assert pow(3, 27, 109) == pow(5, 27, 109) == 1
    assert pow(5, 20, 109) == 35 and pow(37, 27, 109) == 33
    print("N  |S|  determinant  nullity  |H|  phi(N)  least outsider")
    for n in cases:
        pair, visited = backtrack(n, 3, factors, least)
        assert pair is None
        labels = sorted(visited)
        rows = exponent_matrix(n, labels, least)
        det, relations = determinant_and_left_relations(rows)
        group = subgroup(n, labels)
        units = {a for a in range(1, n) if gcd(a, n) == 1}
        assert n - 1 in group
        if det:
            assert abs(det) % (len(group) // 2) == 0
        for v in relations:
            check_relation(n, labels, rows, v)
        outside = units - group
        r = min(outside) if outside else None
        print(n, len(labels), det, len(relations), len(group), len(units), r)
        restarts = list(subgroup_restarts(n, visited, factors, least))
        if r is None:
            assert not restarts
        else:
            assert r in primes and 2 * r < n and n - r in outside
            assert restarts[0][0] == r
            for seed, children, pair in restarts:
                print(f"  {n-seed} has outside factors {children}, restart found {pair}")
        if n == 6142:
            weights = {13: 1, 227: 1, 19: -1, 157: -1}
            check_relation(n, labels, rows, [weights.get(p, 0) for p in labels])
            product_a, product_b = 13 * 227, 19 * 157
            lhs = product_b * (13 + 227) - product_a * (19 + 157)
            assert Fraction(lhs, product_b - product_a) == n
            print(f"  four-prime relation gives {product_b-product_a} N = {lhs}")


if __name__ == "__main__":
    main()
