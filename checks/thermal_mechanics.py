"""Independent finite and numerical checks for The Science of Possibility, Chs 21–31.

Run with Python 3.8+ and the standard library. Examples use constructed data.
No empirical calibration, experimental result or infinite limit is inferred.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, isclose, log, pi


def records():
    first = "00 01 11 10 11 01 11 10".split()
    second = "00 01 00 10 00 01 11 10".split()
    for row, expected in ((first, [1, 4, 3]), (second, [3, 4, 1])):
        moves = list(zip(row, row[1:] + row[:1]))
        assert all(sum(x != y for x, y in zip(a, b)) == 1 for a, b in moves)
        for i in (0, 1):
            assert Counter(a[i] + b[i] for a, b in moves)["01"] == 2
            assert Counter(a[i] + b[i] for a, b in moves)["10"] == 2
        assert [sum(x.count("1") == k for x in row) for k in range(3)] == expected
    assert all(int(first[(i + 2) % 8], 2) + int(b, 2) == 3 for i, b in enumerate(second))
    for total, ratio in ((2, Q(3, 8)), (4, Q(9, 4))):
        c = Counter(sum(x[:4]) for x in product((0, 1), repeat=8) if sum(x) == total)
        assert Q(c[2], c[1]) == ratio
    for cap, mean in ((1, Q(1, 3)), (2, Q(4, 7))):
        weights = [Q(1, 2)**k for k in range(cap + 1)]
        assert sum(k * w for k, w in enumerate(weights)) / sum(weights) == mean
    assert [comb(8, i) for i in (2, 3, 6, 7)] == [28, 56, 28, 8]
    print("21–22  Paired returns, four within eight, mode means and chemical ratios agree.")


def muscle():
    # Reconstruct the whole profile from adjacent ratios, not from its total.
    heights = [Q(1)]
    for k in range(4):
        heights.append(heights[-1] * Q(4-k, k+1))
    assert heights == [1, 4, 6, 4, 1]
    # Count pairs of actual assignments before applying the analytic formula.
    states = list(product((0, 1), repeat=4))
    pairs = Counter(sum(b) - sum(a) for a in states for b in states)
    assert [pairs[s] for s in range(-4, 5)] == [1, 8, 28, 56, 70, 56, 28, 8, 1]
    assert sum(sum(a) == sum(b) == 2 for a, b in product(states, repeat=2)) == 36
    assert sum(sum(a) == 2 and a == b for a, b in product(states, repeat=2)) == 6
    area = Q(sum(pairs.values()), pairs[0])
    assert area == Q(128, 35)
    # Compute shortening coefficients from interval and recurrence assignments.
    def hill(weights, intervals):
        n = len(weights) - 1
        mean = sum(p * d for p, d in zip(weights, intervals))
        r0, d, f0 = 3, 8, 7
        v0 = n * r0 * mean
        return (f0 * d * r0 / v0) / f0

    p = [h / 16 for h in heights]
    assert hill(p, [8 * w for w in p]) == Q(32, 35) == area / 4
    assert hill(p, [Q(8, 4)] * len(p)) == 1
    # A change in standard phosphate activity at the same occupancy lowers force.
    def force(activity):
        return (4 / 8) * (5 - log(activity) + log(3/2))
    assert isclose((force(2) - force(1)) * 8 / 4, -log(2))
    # Exact finite sums, with the printed rounding and the Wallis brackets.
    for n, printed in ((4, ("0.914286", "3.343673")),
                       (10, ("0.567546", "3.221089")),
                       (100, ("0.177467", "3.149456"))):
        p = [Q(comb(n, k), 2**n) for k in range(n + 1)]
        assert sum(v*v for v in p) == Q(comb(2*n, n), 4**n)
        alpha = hill(p, [8 * w for w in p])
        upper = n * alpha**2
        assert (1 - Q(1, 4*n)) * upper < pi < upper
        assert tuple(f"{float(x):.6f}" for x in (alpha, upper)) == printed
    print("23     Agreement 70/256, area 128/35, heat ratio 32/35, uniform control 1.")
    print("       All three balanced examples and the phosphate sign check passed.")


def biology():
    def pairings(items):
        if not items:
            return 1
        return sum(pairings(items[1:i] + items[i+1:]) for i in range(1, len(items)))
    assert pairings(tuple(range(8))) == 105
    for kf, ku, target in ((100, 2, Q(5, 6)), (10, 5, Q(1, 6))):
        assert Q(2*kf, 2*kf + 20*ku) == target
    # Same work on the chamber fluid, different forward volumes.
    volume, high, low = 8, 6, 1
    work = sum(-p * dv for p, dv in [(low, volume), (high, -volume)])
    assert work == (high - low) * volume
    assert [volume - back for back in (0, volume // 4)] == [8, 6]
    assert Q(3, 4) * 4 >= 3 > Q(3, 4) * 2
    assert [10 * c for c in (2, 8)] == [20, 80]
    offspring = [Q(1, 2) * w for w in (2, 3)]
    assert [v/sum(offspring) for v in offspring] == [Q(2, 5), Q(3, 5)]
    print("24–26  Folding, ventricular work, renewal and selection examples agree.")


def mechanics():
    for frame, total, changes in ((0, 3, [-4, 4]), (1, 0, [0, 0])):
        pin, pout, work = [], [], []
        for m, a, b in ((1, 3-frame, -1-frame), (2, -frame, 2-frame)):
            pin.append(m * a)
            pout.append(m * b)
            work.append(Q(m, 2) * (b*b - a*a))
        assert sum(pin) == sum(pout) == total
        assert [b-a for a, b in zip(pin, pout)] == [-4, 4]
        assert work == changes
    assert 6 / Q(2, 3) == 9
    def allowed(n):
        return [s for s in product((0, 1), repeat=n) if not any(a*b for a, b in zip(s, s[1:]))]
    reports = {(s[0], sum(s), s[-1]) for s in allowed(4)}
    parent = Counter(i[1] + j[1] for i, j in product(reports, repeat=2) if not i[2]*j[0])
    fine = Counter()
    for s in allowed(8):
        fine[sum(s)] += 2**sum(s)
    assert [parent[i] for i in range(5)] == [1, 6, 14, 14, 5]
    assert [fine[i] for i in range(5)] == [1, 16, 84, 160, 80]
    for turn, expected in ((1, [[1, -2, 3, -1, 2, -3]]),
                           (-1, [[1, -3], [-1, 2], [-2, 3]])):
        def step(x):
            delta = turn if x > 0 else 1
            return (-1 if x > 0 else 1) * ((abs(x) - 1 + delta) % 3 + 1)
        assert {x for face in expected for x in face} == {1, -1, 2, -2, 3, -3}
        for face in expected:
            assert [step(x) for x in face] == face[1:] + face[:1]
        assert (2 - (2 - 3 + len(expected))) // 2 == (turn + 1) // 2
    print("27–29  Frames, two wells and both oriented face traces agree.")


def fluid():
    for j in ((0, 0, 0), (7, 7, 7)):
        assert [j[i-1] - j[i] for i in range(3)] == [0, 0, 0]
    # Integrate the parabolic profile algebraically after dividing by pi.
    radius, length, pressure, viscosity = 2, 5, 7, 3
    coefficient = Q(pressure, 4*viscosity*length)
    flow = 2 * coefficient * radius**4 * (Q(1, 2) - Q(1, 4))
    assert flow == Q(radius**4 * pressure, 8*viscosity*length)
    shear = 2 * viscosity * coefficient * radius
    assert shear * 2 * radius * length == pressure * radius**2
    ratios = [(Q(64, 8**s), Q(64, 4**s), Q(8, 4**s)) for s in range(4)]
    assert ratios == [(64, 64, 8), (8, 16, 2), (1, 4, Q(1, 2)), (Q(1, 8), 1, Q(1, 8))]
    for h in (Q(1, 1000), Q(1, 200), Q(9, 1000)):
        radial, axial, speed = Q(1, 2), Q(1, 2)-h, -Q(1, 2)-h
        mass = 2*radial + axial
        assert mass + speed == 1 - 2*h > 0
        assert mass + 2*speed == Q(1, 2) - 3*h > 0
        assert 2*radial + 2*speed == -2*h < 0
    print("30–31  Flow, wall stress, support ratios and sample scaling exponents agree.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are enabled.")
    for test in (records, muscle, biology, mechanics, fluid):
        test()
