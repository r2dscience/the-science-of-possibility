"""The Science of Possibility, Part I. Run with Python 3, no packages required.

Enumerate the finite examples directly. These checks concern the declared
counting rules. They use no experimental measurements or fitted parameters.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, permutations


def bits(n):
    return product((0, 1), repeat=n)


def sites():
    before, after = (1, 1, 0, 0), (1, 0, 1, 0)

    def pair(x):
        return sum(x[:2]), sum(x[2:])

    print("1. Four sites")
    assert pair(before) == (2, 0) and pair(after) == (1, 1)
    assert sum(before) == sum(after) == 2
    for name, read, expected in [("sites", lambda x: x, 1),
                                 ("pairs", pair, 4), ("total", sum, 6)]:
        count = sum(read(x) == read(after) for x in bits(4))
        assert count == expected
        print(f"  {name:5}  {read(before)} -> {read(after)}    {count} compatible")
    assert Counter(map(sum, bits(4))) == {0: 1, 1: 4, 2: 6, 3: 4, 4: 1}


def support():
    print("4. Replacing both attachments under continuous support")
    paths = Counter()
    for sequence in permutations(range(4)):
        state = [1, 1, 0, 0]
        minimum = 2
        pattern = ""
        for i in sequence:
            state[i] = 1 - state[i]
            pattern += "A" if state[i] else "R"
            minimum = min(minimum, sum(state))
        assert state == [0, 0, 1, 1]
        paths[pattern, minimum] += 1
    good = {p: n for (p, m), n in paths.items() if m >= 2}
    assert sum(paths.values()) == 24 and good == {"AARR": 4, "ARAR": 4}
    print("  Of 24 passages, 4 attach twice first and 4 alternate from attachment.")
    print("  Exactly those 8 preserve at least two attachments throughout.")


def allocations(total, places):
    """All ordered ways to share total among places, with zeros allowed."""
    if places == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in allocations(total - first, places - 1):
            yield (first,) + tail


def distribution(x):
    return "".join(map(str, sorted(x)))


def boltzmann():
    rows = defaultdict(list)
    for x in allocations(7, 7):
        rows[distribution(x)].append(x)
    assert len(rows) == 15 and sum(map(len, rows.values())) == 1716
    print("2. Seven molecules, 15 distributions, 1716 arrangements")
    print("  Start    Change   Result   Histories  Per end  Ends    Shares by history / end")
    # Each line gives the result, histories, histories per endpoint and endpoints.
    expected = {
        "0001114": {0: ("0011114", 420, 4, 105), 1: ("0001124", 420, 1, 420),
                    4: ("0001115", 140, 1, 140)},
        "0001222": {0: ("0011222", 420, 2, 210), 1: ("0002222", 140, 4, 35),
                    2: ("0001223", 420, 1, 420)},
    }
    for start, table in expected.items():
        assert len(rows[start]) == 140
        branches = defaultdict(Counter)
        all_ends = Counter()
        for x in rows[start]:
            for i, level in enumerate(x):
                y = x[:i] + (level + 1,) + x[i + 1:]
                branches[level][y] += 1
                all_ends[y] += 1
        histories, ends = sum(all_ends.values()), len(all_ends)
        assert (histories, ends) == (980, 665)
        assert sum(map(len, branches.values())) == ends
        twice = sum(n == 2 for n in all_ends.values())
        assert twice == {"0001114": 0, "0001222": 210}[start]
        assert branches.keys() == table.keys()
        for j, branch in sorted(branches.items()):
            # Check that each branch has one distribution and uniform degeneracy.
            result, = set(map(distribution, branch))
            ways, = set(branch.values())
            h, e = sum(branch.values()), len(branch)
            assert (result, h, ways, e) == table[j]
            p, q = Fraction(h, histories), Fraction(e, ends)
            if j == 0:
                assert p == Fraction(3, 7)
                assert q == Fraction(3 if start == "0001114" else 6, 19)
            print(f"  {start}  {j} -> {j+1}   {result}    {h:3}        {ways}     {e:3}       {p} / {q}")
        print(f"  {histories} histories, {ends} endpoints, {twice} reached exactly twice")


def completions():
    print("3. Complete pairs of local assignment and compatible mark")
    for marks, expected, share in [((1, 1), (4, 6), Fraction(3, 5)),
                                   ((3, 2), (12, 12), Fraction(1, 2)),
                                   ((4, 1), (16, 6), Fraction(3, 11)),
                                   ((1, 3), (4, 18), Fraction(9, 11))]:
        pairs = {(x, mark) for x in bits(4) if sum(x) in (1, 2)
                 for mark in range(1, marks[sum(x) - 1] + 1)}
        counts = Counter(sum(x) for x, mark in pairs)
        a, b = counts[1], counts[2]
        assert (a, b) == expected and Fraction(b, len(pairs)) == share
        print(f"  {marks} marks -> {(a, b)} pairs, difference {b-a:+d}, share of b = {share}")


def ring():
    print("4. Four occupied places, all adjacent totals equal to four")
    # Each place must admit at least one choice, leaving at most three next door.
    solutions = [x for x in product(range(1, 4), repeat=4)
                 if all(x[i - 1] + x[i] == 4 for i in range(4))]
    assert solutions == [(1, 3, 1, 3), (2, 2, 2, 2), (3, 1, 3, 1)]
    assert [sum(x[:3]) for x in solutions] == [5, 6, 7]
    for x in solutions:
        print(f"  {x} -> first three admit {sum(x[:3])}")


def complete(five):
    """Use each mark until one quota is filled. Ignore remaining marks."""
    word = ()
    for bit in five:
        word += (bit,)
        if word.count(bit) == 3:
            return word + (1 - bit,) * (6 - len(word))
    raise AssertionError("Five binary marks must fill a quota of three.")


def endings():
    print("4. Six places with three of each kind")
    words = {w for w in bits(6) if sum(w) == 3}
    inputs = Counter(map(complete, bits(5)))
    assert set(inputs) == words and inputs[(1, 1, 1, 0, 0, 0)] == 4
    unlike = {w for w in words if w[-1] != w[-2]}
    assert (len(unlike), len(words)) == (12, 20)
    assert (sum(inputs[w] for w in unlike), sum(inputs.values())) == (12, 32)
    for name, weights in [("words", Counter(words)), ("inputs", inputs)]:
        n, d = sum(weights[w] for w in unlike), sum(weights.values())
        print(f"  Equal {name} -> unlike endings {n}/{d} = {Fraction(n, d)}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that Python checks assertions.")
    for check in (sites, boltzmann, completions, ring, endings, support):
        check()
    print("All finite counts verified.")
