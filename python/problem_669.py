"""Problem 669: The king's banquet seating for a Fibonacci number of knights.
https://projecteuler.net/problem=669
Approach: For n = F_m the seating path A_m is built from A_{m-1} by
inserting the two new knights F_m-a and a+F_{m-1} into every adjacent pair
(a, b) with a+b = F_{m-2}, prepending F_{m+1}/2 when m = 2 mod 3, and
appending F_m.  An edge whose ends sum to F_s expands after a fixed number
of steps into a block whose length depends only on the remaining steps, so
the required position is located by generating A_30 explicitly, skipping
whole edge blocks (including the prepended and appended boundary edges),
and then descending into the single block containing it.
"""

FIB = [0, 1]
for _ in range(2, 200):
    FIB.append(FIB[-1] + FIB[-2])
SUM_INDEX = {FIB[i]: i for i in range(2, 200)}


def generate(m):
    """Seating path A_m as a list, for modest m."""
    path = [1]
    for step in range(3, m + 1):
        new = []
        if step % 3 == 2:
            new.append(FIB[step + 1] // 2)
        for i, a in enumerate(path):
            new.append(a)
            if i + 1 < len(path) and a + path[i + 1] == FIB[step - 2]:
                new.append(FIB[step] - a)
                new.append(a + FIB[step - 1])
        new.append(FIB[step])
        path = new
    return path


def block_edges(remaining):
    """Edges in the expansion of an edge summing to F_s up to level s+remaining."""
    # G(d) = 2 G(d-2) + G(d-3), G(d) = 1 for d <= 1.
    values = [1, 1]
    for d in range(2, remaining + 1):
        values.append(2 * values[d - 2] + (values[d - 3] if d >= 3 else 1))
    return values[remaining] if remaining >= 0 else 1


def _segment_vertex(a, b, level, target_level, target_edge):
    """Vertex at the end of edge `target_edge` in the expansion of edge a-b."""
    while level < target_level:
        mid = min(target_level, level + 12)
        verts = [a, b]
        for step in range(level + 1, mid + 1):
            new = [verts[0]]
            for i in range(len(verts) - 1):
                x, y = verts[i], verts[i + 1]
                if x + y == FIB[step - 2]:
                    new.append(FIB[step] - x)
                    new.append(x + FIB[step - 1])
                new.append(y)
            verts = new
        for i in range(len(verts) - 1):
            x, y = verts[i], verts[i + 1]
            block = block_edges(target_level - SUM_INDEX[x + y])
            if target_edge < block:
                a, b, level = x, y, mid
                break
            target_edge -= block
        else:  # pragma: no cover - target is always inside the segment
            raise ValueError("target edge outside segment")
    return b


def kth_knight(m, k, base=30):
    """k-th knight (1-indexed from the king's left) for n = F_m."""
    if k == 1:
        return generate(m)[0] if m <= base else FIB[m + 1] // 2 if m % 3 == 2 else kth_knight(m - 1, 1, base)
    target_edge = k - 2
    base = min(base, m - 1)
    path = generate(base)
    blocks = []
    # Boundary edges added by prepends after the base level, leftmost first.
    for step in range(m, base, -1):
        if step % 3 == 2:
            blocks.append((FIB[step + 1] // 2, FIB[step - 2] // 2, step))
    for i in range(len(path) - 1):
        blocks.append((path[i], path[i + 1], base))
    for step in range(base + 1, m + 1):
        blocks.append((FIB[step - 1], FIB[step], step))
    for a, b, level in blocks:
        block = block_edges(m - SUM_INDEX[a + b])
        if target_edge < block:
            return _segment_vertex(a, b, level, m, target_edge)
        target_edge -= block
    raise ValueError("k out of range")


def solve():
    return kth_knight(83, 10_000_000_000_000_000)


if __name__ == "__main__":
    print(solve())
