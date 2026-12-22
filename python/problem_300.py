"""Problem 300: Exact average, over all binary strings of length 15, of the best achievable number of hydrophobic contacts in a lattice folding.
Approach: Enumerate self-avoiding walks up to symmetry, keep the maximal contact maps, and score every string against them with NumPy.
Answer: 8.0540771484375
"""
import numpy as np

def solve():
    n = 15
    size, off = 2 * n + 1, n
    grid = [[-1] * size for _ in range(size)]
    pair_index = {}
    for i in range(n):
        for j in range(i + 2, n):
            pair_index[(i, j)] = len(pair_index)
    maps = set()
    def dfs(k, x, y, mask, turned):
        if k == n:
            maps.add(mask)
            return
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if dy == -1 and not turned:
                continue
            nx, ny = x + dx, y + dy
            if grid[ny + off][nx + off] != -1:
                continue
            new_mask = mask
            for dx2, dy2 in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                j = grid[ny + dy2 + off][nx + dx2 + off]
                if j != -1 and j < k - 1:
                    new_mask |= 1 << pair_index[(j, k)]
            grid[ny + off][nx + off] = k
            dfs(k + 1, nx, ny, new_mask, turned or dy != 0)
            grid[ny + off][nx + off] = -1
    grid[off][off] = 0
    grid[off][off + 1] = 1
    dfs(2, 1, 0, 0, False)
    maximal = []
    by_edge = {}
    for mp in sorted(maps, key=lambda v: -bin(v).count("1")):
        if mp == 0:
            if not maximal:
                maximal.append(mp)
            continue
        # Only maximal maps containing the rarest edge of mp can cover it.
        edges = [i for i in range(len(pair_index)) if mp >> i & 1]
        rarest = min(edges, key=lambda i: len(by_edge.get(i, ())))
        if any(mp & kept == mp for kept in by_edge.get(rarest, ())):
            continue
        maximal.append(mp)
        for i in edges:
            by_edge.setdefault(i, []).append(mp)
    pairs = [p for p, _i in sorted(pair_index.items(), key=lambda kv: kv[1])]
    total_strings = 1 << n
    bits = np.zeros((n, total_strings), dtype=bool)
    arange = np.arange(total_strings)
    for i in range(n):
        bits[i] = (arange >> i) & 1 == 1
    best = np.zeros(total_strings, dtype=np.int8)
    for mp in maximal:
        score = np.zeros(total_strings, dtype=np.int8)
        bit = 0
        while mp:
            if mp & 1:
                i, j = pairs[bit]
                score += bits[i] & bits[j]
            mp >>= 1
            bit += 1
        np.maximum(best, score, out=best)
    consec = np.zeros(total_strings, dtype=np.int8)
    for i in range(n - 1):
        consec += bits[i] & bits[i + 1]
    total = int((best.astype(int) + consec.astype(int)).sum())
    # total / 2^15 is a terminating decimal; print it exactly.
    scaled = total * 5 ** 15
    digits = str(scaled).rjust(16, "0")
    return (digits[:-15] + "." + digits[-15:]).rstrip("0").rstrip(".")

if __name__ == "__main__":
    print(solve())
