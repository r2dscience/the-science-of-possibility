"""Finite checks and numerical spot tests for Parts III and VII.

Run with Python 3.9 or later. No network, packages or data files are required.
All counts and rational contrasts are compared exactly. Floating-point tests
are confined to specified limits, rounded physical examples and unit changes.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import acos, comb, cos, degrees, exp, isclose, log, pi, prod, sqrt


def close(a, b):
    assert isclose(a, b, rel_tol=1e-10, abs_tol=1e-10), (a, b)


def dot(a, b):
    return sum(i*j for i, j in zip(a, b))


def geometry():
    sites = list(product(range(2), repeat=8))
    for j, target in zip((2, 3, 4), ((16, 6), (24, 24), (16, 36))):
        count = Counter(sum(s[:4]) for s in sites if sum(s) == j)
        assert (count[1], count[2]) == target
    counts = Counter(map(sum, product(range(2), repeat=4)))
    assert sum(v*v for v in counts.values()) == 70
    lower, upper = F(0), F(5)
    for m in range(1, 101):
        hi = F(16**m, m*comb(2*m, m)**2)
        lo = hi * (1-F(1, 4*m))
        assert lower < lo < pi < hi < upper
        if m == 2:
            assert (lo, hi) == (F(28, 9), F(32, 9))
        lower, upper = lo, hi
    profiles = [v for v in product(range(3), repeat=3) if any(v)]
    # Exhaust all 17,576 positive three-profile catalogues on this finite grid.
    for parts in product(profiles, repeat=3):
        whole = tuple(map(sum, zip(*parts)))
        norms = [dot(a, a) for a in parts]
        ratios = [F(dot(a, whole)**2, dot(a, a)*dot(whole, whole)) for a in parts]
        assert 1 <= 3*max(ratios) <= 3
        eq = len(set(norms)) == 1 and all(not dot(a, b) for a, b in combinations(parts, 2))
        assert (3*max(ratios) == 1) == eq
    for a, b, c in profiles:
        q, cross = a*a+b*b+c*c, a*b+b*c+c*a
        assert (3*F((a+b+c)**2, 3*q)-1)/2 == F(cross, q)
    assert round(degrees(acos(1/sqrt(3))), 4) == 54.7356
    print("13–14  Four-in-eight counts, 70 agreements, nested bounds and simultaneous angles")


def references():
    for right, depth, moment in [((0, 2), (3, 3), 32), ((2, 0), (6, 2), 40)]:
        pairs = list(zip((4, 6), right))
        assert tuple(F(12, x-y) for x, y in pairs) == depth
        def m2(t):
            return sum(((1-t)*x+t*y)**2 for x, y in pairs)
        t = F(1, 4)
        assert ((1-t)*m2(0)+t*m2(1)-m2(t))/(t*(1-t)) == moment
    assert [sum(sqrt(p*q) for p, q in runs) for runs in
            [[(4, 1), (1, 4)], [(2, 2), (3, 3)]]] == [4, 5]
    assert next(t for t in range(1, 61) if t % 12 == t % 5 == 0) == 60
    def report(v):
        a,b,c,d = v
        return (a+b+c+d, a+b-c-d, a-b+c-d, a-b-c+d)
    rows = list(product(range(-1, 2), repeat=4))
    for a in rows:
        for b in rows:
            assert dot(report(a), report(b)) == 4*dot(a,b)
    assert report((-1,1,1,1)) == (2,-2,-2,-2)
    for x,w in [(0, 0), (-1.5, F(3, 5)), (-3, 1)]:
        s = [(a > x)-(a < x) for a in range(-2, 3)]
        assert F(sum(s), sum(map(abs, s))) == w
    assert F(6, 4)*2*10 == 30
    close(F(9, 4)*exp(-log(9/4)), 1)
    print("15–19  Image correspondence, paired duration, dial period, four-cell form, velocity and load")


def joint():
    states = {v for v in product(range(2), repeat=7) if sum(v) == 3}
    assert len(states) == 35
    assert Counter(v[0] for v in states) == {0:20, 1:15}
    edges = set()
    for v in states:
        if not v[0]:
            for j in range(1,7):
                if v[j]:
                    dest = (1,)+v[1:j]+(0,)+v[j+1:]
                    assert dest in states
                    edges.add((v,dest))
    assert len(edges) == 60
    degree = Counter(v for edge in edges for v in edge)
    assert all(degree[v] == 3+v[0] for v in states)
    seen = {min(states)}
    while True:
        expanded = seen | {end for edge in edges if seen.intersection(edge) for end in edge}
        if expanded == seen:
            break
        seen = expanded
    assert seen == states
    assert Counter(v[0] for v in states for _ in range(4-v[0])) == {0:80, 1:45}
    assert F(45,80) == F(15,20)*F(3,4) == F(9,16)
    print("20, 47  35 assignments, connected 60-edge graph, 125 enlarged assignments")


def horizon():
    a = Counter(i//2 for i in range(8))
    b = Counter(2*(i//4)+j//4 for i,j in product(range(8),repeat=2))
    assert a == {k:2 for k in range(4)} and b == {k:16 for k in range(4)}
    assert 5//2 == 2*(4//4)+1//4 == 2
    close(log(8/2)/4, log(8/4)/2)
    for x,y in [(8,2),(4,4),(2,8)]:
        assert ((x+y)//2)**2-((x-y)//2)**2 == 16
    heights = [comb(4,k) for k in range(5)]
    shell = Counter(sum(k != 2 for k in t) for t in product(range(5),repeat=3)
                    if 36 < prod(heights[k] for k in t) <= 144)
    assert shell == {1:6, 2:12, 3:8}
    projected = [(u,v) for u,v in product(heights,repeat=2) if u*v >= 6*4]
    assert len(projected) == 5
    print("40–42, 45  Discrete horizon schedules, reciprocal norm, 26 shell and 5 projected labels")


def orbit():
    marks = (4,10,16,10)
    labels = [80//m for m in marks for _ in range(m)]
    assert sum(labels) == 320 and dot(labels,labels) == 3280
    assert F(sum(labels)**2,len(labels)*dot(labels,labels)) == F(32,41)
    e,j = F(3,5),F(4,5)
    for n in (4,8,16,64):
        beta = n/sum(1/(1-e*cos(2*pi*k/n)) for k in range(n))
        t = e/(1+j)
        close(beta, j*(1-t**n)/(1+t**n))
    close(beta,j)
    # Differentiating the reciprocal polar radius gives u'' + u = 1/p.
    a,b,period = 10,8,7
    area_rate = pi*a*b/period
    close(4*area_rate**2/(a*(1-e**2)),4*pi**2*a**3/period**2)
    print("43  32/41, point limit 4/5 and the Kepler coefficient")


def lunar():
    ap,pe = F("46.2"), F("30.4")
    adot = (ap+pe)/2
    assert adot == F("38.30")
    assert round(float((ap-pe)/2-F("0.0549")*adot),1) == 5.8
    # Rates from the four specified entries of Daher et al., Table 6, mm/yr.
    before = list(map(F, ("31.300","2.230","4.980","0.283")))
    coeff = (2,3,2,3)
    tides = (2,2,1,1)
    weights = [x/c for x,c in zip(before,coeff)]
    def read(q):
        x = 2*sum(q)
        y = q[1]+q[3]
        z = -dot(q,tides)
        return x,y,z
    assert tuple(3000*x for x in read(weights)) == (113866,2513,-106113)
    # For arbitrary common positive f,g the exchange in the two orders has
    # coefficients (0, +k) and (0, -k), so both cancel in their sum.
    for integer in range(-283,2231):
        k = F(integer,3000)
        q = [x+sign*k for x,sign in zip(weights,(1,-1,-1,1))]
        assert min(q) >= 0 and read(weights) == read(q)
        assert dot(q,coeff) == sum(before) == F("38.793")
        for row,target in [(slice(2),k), (slice(2,4),-k)]:
            delta = [x-y for x,y in zip(q[row],weights[row])]
            assert dot(delta,tides[row]) == 0 and -dot(delta,coeff[row]) == target
        if integer == 1500:
            assert [x*c for x,c in zip(q,coeff)] == list(map(F, ("32.3","0.73","3.98","1.783")))
    print("44  Lunar scale and form, all 2,514 integer exchanges and both power subtotals")


def renewal():
    for m in range(1,9):
        reached = set()
        for p in product(range(2),repeat=m):
            s = i = 0
            word = ()
            for fresh in p+(sum(p)%2,0):
                s,i,word = s^i,fresh,word+(i,)
            assert (s,i) == (0,0) and word[1:-1] == p
            reached.add(tuple(1-bit for bit in word[1:-1]))
        assert len(reached) == 2**m
    print("46  Distinct complementary endings with common renewed label through m = 8")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    for test in (geometry,references,joint,horizon,orbit,lunar,renewal):
        test()
