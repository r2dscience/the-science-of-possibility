"""Finite checks for Part II. These verify the constructions under their premises."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def records():
    complete = {("a", "x", "u"), ("b", "x", "v")}
    left = {(a, x) for a, x, u in complete}
    right = {(x, u) for a, x, u in complete}
    joined = {(a, x, u) for a, x in left for y, u in right if x == y}
    assert complete < joined and len(joined) == 4
    sites = list(combinations(range(4), 2))
    assert [len({tuple(2 - (i in pair) for i in range(n)) for pair in sites})
            for n in (1, 2, 3)] == [2, 4, 6]


def support():
    for total, expected in zip((2, 3, 4), (Q(3, 8), Q(1), Q(9, 4))):
        table = Counter(sum(x[:4]) for x in product((0, 1), repeat=8) if sum(x) == total)
        assert sum(table.values()) == comb(8, total)
        assert Q(table[2], table[1]) == expected
        assert expected == Q(6, 4) * Q(comb(4, total - 2), comb(4, total - 1))


def columns():
    # Ratios before logarithms. Each native member occurs exactly once.
    native, width, height = (3, 2, 3), (3, 4, 5), (3, 4, 3)
    occupied = [sum(1 for _ in range(n) for _ in range(w) for j in range(h) if j < 3)
                for n, w, h in zip(native, width, height)]
    assert occupied == [27, 24, 45]
    net = Q(1)
    for j, (sign, expected) in enumerate(((1, Q(4, 3)), (-1, Q(5, 4)))):
        possibility = Q(width[j + 1] * height[j + 1], width[j] * height[j])
        retention = Q(4, 3) ** sign
        asymmetry = possibility / retention
        assert asymmetry == expected
        assert Q(occupied[j + 1], occupied[j]) == Q(native[j + 1], native[j]) * asymmetry
        net *= asymmetry
    assert net == Q(5, 3) == Q(4, 3) * Q(5, 4)
    assert 2 * 3 == 1 * 6  # representative tally times reading per return


def exchanges(n, heads):
    # A row is the set of places showing heads. Preserve both marks.
    places = frozenset(range(n))
    def rows(k):
        return [frozenset(c) for c in combinations(range(n), k)]
    forward = {(x - {i}, y | {j}, i, j)
               for x, y in product(rows(heads), repeat=2) for i in x for j in places - y}
    reverse = {(x, y, i, j)
               for x in rows(heads - 1) for y in rows(heads + 1)
               for i in places - x for j in y}
    assert forward == reverse
    old = Counter((x | {i}, y - {j}) for x, y, i, j in reverse)
    new = Counter((x, y) for x, y, i, j in forward)
    return old, new


def legs_and_background():
    old, new = exchanges(5, 2)
    assert (len(old), len(new)) == (100, 50)
    assert set(old.values()) == {6} and set(new.values()) == {12}
    assert sum(old.values()) == sum(new.values()) == 600
    assert Q(len(new), len(old)) == Q(2 * 3, 3 * 4) == Q(6, 12)
    old, new = exchanges(2, 1)
    assert (len(old), len(new)) == (4, 1)
    assert sum(list(old.values())[:2]) == 2 < sum(new.values()) == 4

    def candidate(read):
        demands = defaultdict(set)
        for s, i, j in product((0, 1), repeat=3):
            demands[read(s, i, j)].add(s ^ i)
        return len(demands), all(len(values) == 1 for values in demands.values())

    assert candidate(lambda s, i, j: (s, i)) == (4, True)
    assert candidate(lambda s, i, j: (i, j)) == (4, False)
    assert candidate(lambda s, i, j: s ^ i) == (2, True)
    assert candidate(lambda s, i, j: (s ^ i, j)) == (4, True)
    assert [625 * Q(36, 25) ** i for i in range(3)] == [625, 900, 1296]
    b = [Q(4)]
    for factor in (Q(9, 4), Q(16, 9)) * 2:
        b.append(b[-1] * factor)
    assert b == [4, 9, 16, 36, 64]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    records()
    support()
    columns()
    legs_and_background()
    print("Part II verified. 600 marked exchanges. 100 and 50 completed cases.")
