"""Problem 260: Sum the losing configurations of a three-pile stone game up to 1000.
Approach: Process configurations by their largest pile.  Bitmasks record
which pairs, coordinate differences and difference pairs have already occurred
in losing configurations, leaving exactly the candidates that cannot move to
an earlier losing configuration; within a layer they are chosen greedily.
Answer: 167542057
"""


def solve():
    n = 1000
    unused = [((1 << (n + 1)) - 1) ^ ((1 << x) - 1) for x in range(n + 1)]
    rev_allowed = [(1 << (n + 1)) - 1 for _ in range(n + 1)]
    good_y = [(1 << (n + 1)) - 1 for _ in range(n + 1)]
    good_diff = [(1 << (s + 1)) - 1 for s in range(n + 1)]
    total = 0
    for z in range(n + 1):
        limit = (1 << (z + 1)) - 1
        candidates = []
        shift = n - z
        for x in range(z + 1):
            s = z - x
            mask = (unused[x] & (good_diff[s] << x)
                    & (rev_allowed[x] >> shift) & good_y[s] & limit)
            while mask:
                lsb = mask & -mask
                y = lsb.bit_length() - 1
                mask -= lsb
                candidates.append((x + y, x, y))
        candidates.sort()
        used_x, used_y, used_a = set(), set(), set()
        chosen = []
        for _, x, y in candidates:
            a = y - x
            if x in used_x or x in used_y or y in used_y or a in used_a:
                continue
            chosen.append((x, y))
            used_x.add(x)
            used_y.add(y)
            used_a.add(a)
        for x, y in chosen:
            total += x + y + z
            a, b = y - x, z - y
            unused[x] &= ~(1 << y)
            unused[x] &= ~(1 << z)
            unused[y] &= ~(1 << z)
            good_diff[a + b] &= ~(1 << a)
            for value, diff in ((x, b), (y, z - x), (z, a)):
                rev_allowed[value] &= ~(1 << (n - diff))
                good_y[diff] &= ~(1 << value)
    return total


if __name__ == "__main__":
    print(solve())
