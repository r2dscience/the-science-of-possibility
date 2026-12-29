"""The Science of Possibility. Worked comparisons from Parts VI and VIII.

Run with Python 3.9 or later using the standard library. These finite checks
exercise the examples in the text, not general proofs or experimental data.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import ceil, comb, cos, exp, factorial as fac, gcd, isclose, lcm, log, log2, pi, radians, sin, sqrt


def binary(n, k):
    return [w for w in product(range(2), repeat=n) if sum(w) == k]


def joint_readings():
    histories = binary(4, 2)
    assert Counter(v[0] == v[1] for v in histories) == {True: 2, False: 4}
    for j in (2, 4, 16):
        x = 2 * log(j)
        assert isclose((exp(x) - 1) / (exp(x / 2) - 1), j + 1)
    for parity in (0, 1):
        triples = [w for w in product(range(2), repeat=3) if sum(w) % 2 == parity]
        for i, j in combinations(range(3), 2):
            assert len({(w[i], w[j]) for w in triples}) == 4
    assert [abs(1 + complex(cos(a), sin(a))) ** 2 < 1e-20 for a in (0, pi / 2, pi)] == [False, False, True]
    for a, b, c, d in product((-1, 1), repeat=4):
        assert abs(a * (c + d) + b * (c - d)) == 2
    correlations = [-cos(x - y) for x in (0, pi / 2) for y in (pi / 4, -pi / 4)]
    assert isclose(abs(sum(correlations[:3]) - correlations[3]), 2 * sqrt(2))
    print("32–35  Four returns, thermal ratios, three binary entries and CHSH checked.")


def ring():
    for k, count, ratio in [(2, 80, Q(2)), (3, 405, Q(4, 3))]:
        # The exceptional region is k. Ordinary labels are 0 through k-1.
        rows = {w for w in product(range(k + 1), repeat=5) if w.count(k) == 1}
        assert len(rows) == count
        completions = Counter(w[0] for w in rows)
        assert len({completions[i] for i in range(k)}) == 1
        assert Q(completions[0], completions[k]) == ratio
        for w in rows:
            rotated = w[-1:] + w[:-1]
            assert rotated in rows
            v = [log(completions[i]) for i in w]
            assert isclose(sum((v[j] - v[j - 1])**2 for j in range(5)), 2 * log(ratio)**2)
        print(f"36, 51  {count} records. Per local label {completions[0]} and {completions[k]}. Ratio {ratio}.")


def signed(ell, m, q):
    return sum((-1)**i * comb(ell, i) * comb(ell, i + m) * q**i * (1 - q)**(ell - i)
               for i in range(ell + 1) if 0 <= i + m <= ell)


def angular():
    for n in range(1, 21):
        for a in range(n + 1):
            for b in range(n - a + 1):
                x, y, z = (Q(i, n) for i in (a, b, n - a - b))
                e = (3 * (x*x + y*y + z*z) - 1) / 2
                assert e == ((3*x - 1)**2 + 3*(y - z)**2) / 4
                assert e + 3*(x*y + x*z + y*z) == 1
    scan = 1 - .75 * sin(radians(2 * 22.6))**2
    assert round(scan, 5) == 0.62238 and round(1 - scan, 5) == 0.37762
    for ell in range(13):
        for i in range(21):
            q = Q(i, 20)
            f = {m: signed(ell, m, q) for m in range(-ell, ell + 1)}
            assert sum(fac(ell + m) * fac(ell - m) * abs(f[m] * f[-m]) for m in f) == fac(ell)**2
            if ell == 2:
                assert f[0] == 1 - 6*q*(1-q)
    print(f"37  Angular agreement through N=20 and all orders 0–12 on 21 cap fractions. Scan {scan:.6f}, {1-scan:.6f}.")


def radial():
    # Squared polynomial moments in X, via integral X^m exp(-X) dX = m!.
    for n in range(1, 13):
        assert sum(2 * ell + 1 for ell in range(n)) == n*n
        for ell in range(n):
            k = n - ell - 1
            poly = [Q((-1)**i * comb(k + 2*ell + 1, k - i), fac(i)) for i in range(k + 1)]

            def integral(power):
                return sum(u * v * fac(i + j + 2*ell + power)
                           for i, u in enumerate(poly) for j, v in enumerate(poly))

            assert Q(n, 2) * integral(2) / integral(1) == n**2
            if n == 2 and ell == 0:
                assert poly == [2, -1] and integral(2) / 4 == 2 and integral(1) / 4 == Q(1, 2)
            if n == 2 and ell == 1:
                assert poly == [1] and integral(2) == 24 and integral(1) == 6
    # Link reweighting. Check the first-degree eigenfunction and its scaled node.
    for u in (2, 10, 100, 10000):
        alpha, beta = Q(u*u), Q((u + 1)**2)
        center = (alpha**2 + 4*alpha*beta + beta**2) / (beta**2 - alpha**2)
        g = (beta - alpha) / (2*u*(u + 1))
        for j in range(1, 25):
            h = j + beta / (alpha + beta)
            actual = (alpha * (j + 1) * h - beta * (j - 1) * (h - 1)) / (2*j)
            assert actual == -(beta-alpha) * (j-center) / 2
    assert abs(g * center - Q(3, 2)) < Q(1, 10**7)
    print("38  Independent polynomial moments yield n² through n=12. Nodes at 2a and, in the alternative limit, 1.5a.")


def modes():
    # Operators apply right to left. Return a coefficient at each surviving record.
    directions = dict(X=(0, 1), x=(1, 0), Y=(1, 2), y=(2, 1))

    def apply(state, word, binary_domain):
        coeff, v = 1, list(state)
        for op in reversed(word):
            i, j = directions[op]
            coeff *= v[i] * (1 - v[j] if binary_domain else 1)
            if not coeff:
                return Counter()
            v[i] -= 1
            v[j] += 1
        return Counter({tuple(v): coeff})

    for binary_domain in (False, True):
        for state in product(range(2 if binary_domain else 6), repeat=3):
            a, b, c = state
            for u, v, excess in [('xX', 'Xx', a-b), ('yY', 'Yy', b-c), ('xY', 'Yx', 0), ('yX', 'Xy', 0)]:
                lhs = apply(state, u, binary_domain)
                lhs.subtract(apply(state, v, binary_domain))
                assert lhs[state] == excess and all(w == state or coeff == 0 for w, coeff in lhs.items())
    for p in range(1, 101):
        assert 2*(p-1)*p - (p-1)**2 == p*p - 1

    p_modes = list(product((-1, 0, 1), (-1, 1)))  # spin projection doubled

    def projections(configs):
        return Counter((sum(x[0] for x in sel), sum(x[1] for x in sel)) for sel in configs)

    def terms(*orders):
        return Counter((m, t) for orbital, twice_spin in orders for m in range(-orbital, orbital + 1)
                       for t in range(-twice_spin, twice_spin + 1, 2))

    carbon_mixed = projections(product(p_modes, repeat=2))
    carbon_same = projections(combinations(p_modes, 2))
    nitrogen = projections(combinations(p_modes, 3))
    assert carbon_mixed == terms(*product((0, 1, 2), (0, 2)))
    assert carbon_same == terms((0, 0), (2, 0), (1, 2))
    assert nitrogen == terms((0, 3), (2, 1), (1, 1))
    assert [sum(xs.values()) for xs in (carbon_mixed, carbon_same, nitrogen)] == [36, 15, 20]
    print("39  Both transfer laws, return determinants through p=100, all magnetic projections of 36, 15 and 20 substates.")


def decisions():
    sites = binary(4, 2)
    masks = [(0, 1), (2, 3), (0,), (2,), (1,), (3,)]
    profiles = [tuple(2 - sum(row[i] for i in m) for m in masks) for row in sites]
    distinct = [len({row[:k] for row in profiles}) for k in (2, 3, 4, 6)]
    assert distinct == [3, 4, 6, 6] and [ceil(log2(k)) for k in distinct] == [2, 2, 3, 3]
    period = 1
    for n in range(2, 11):
        h = len({j * period % n for j in range(n)})
        assert h == n // gcd(n, period)
        if n >= 8:
            assert h == {8: 2, 9: 3, 10: 1}[n]
        period = lcm(period, n)
    commands = [set(x) for x in ('ab', 'bc', 'ac')]
    assert all(a & b for a, b in combinations(commands, 2)) and not set.intersection(*commands)
    rules = ('aabb', 'abab')
    for i, groups in enumerate([[(0, 1), (2, 3)], [(0, 2), (1, 3)]]):
        assert [j for j, rule in enumerate(rules) if all(rule[a] == rule[b] for a, b in groups)] == [i]
    assert {sum(a == b == 1 for a, b in zip((1, 0), order)) for order in permutations((0, 1))} == {0, 1}
    cycle = (0, 1, 3, 2, 3, 1, 3, 2)
    assert set(cycle) == set(range(4)) and cycle.count(0) == 1 and cycle.count(3) == 3
    assert Counter(a ^ b for a, b in zip(cycle, cycle[1:] + cycle[:1])) == {1: 4, 2: 4}
    assert min(k for k in range(233) if k > 232-k) == 117
    print("48–51  Storage minima, residue counts, feasible policies, paired tests and first separating inquiry checked.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    for check in (joint_readings, ring, angular, radial, modes, decisions):
        check()
