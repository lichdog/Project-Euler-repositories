"""Problem 393: Number of ways for ants on a 10x10 grid to move simultaneously to adjacent squares with no collisions or edge crossings.
https://projecteuler.net/problem=393
Approach: A move is a directed cycle cover of the grid graph with no
2-cycles, equivalently a spanning 2-regular subgraph weighted by
2^(number of cycles) for the two orientations of each cycle.  Rows are
processed top to bottom; the state is the pairing of vertical edges
crossing the current cut induced by paths through processed rows.  Adding
a row chooses its horizontal and downward edges so every vertex has
degree 2, updates the pairing, and multiplies by 2 for each cycle closed.
"""
from collections import defaultdict


def _transitions(n, up):
    """(horizontal mask, down mask) pairs giving every vertex degree 2."""
    res = []
    for h in range(1 << (n - 1)):
        down = 0
        ok = True
        for j in range(n):
            left = (h >> (j - 1)) & 1 if j > 0 else 0
            right = (h >> j) & 1 if j < n - 1 else 0
            d = 2 - ((up >> j) & 1) - left - right
            if d not in (0, 1):
                ok = False
                break
            if d:
                down |= 1 << j
        if ok:
            res.append((h, down))
    return res


def _apply(n, state, h, down):
    """New pairing state and number of cycles closed by adding a row."""
    # Nodes: 0..n-1 up plugs, n..2n-1 down plugs, 2n..3n-1 row vertices.
    parent = list(range(3 * n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for j in range(n):
        if state[j] != -1:
            union(j, 2 * n + j)
        if (down >> j) & 1:
            union(n + j, 2 * n + j)
        if j < n - 1 and (h >> j) & 1:
            union(2 * n + j, 2 * n + j + 1)
    seen = {}
    for j in range(n):
        if state[j] != -1:
            if state[j] in seen:
                union(seen[state[j]], j)
            else:
                seen[state[j]] = j
    comp_down = defaultdict(list)
    for j in range(n):
        if (down >> j) & 1:
            comp_down[find(n + j)].append(j)
    roots_with_down = set(comp_down)
    closed = 0
    seen_roots = set()
    for j in range(n):
        r = find(2 * n + j)
        if r in seen_roots:
            continue
        seen_roots.add(r)
        if r not in roots_with_down:
            closed += 1
    new = [-1] * n
    for label, cols in enumerate(comp_down.values()):
        # Each path component has exactly two downward endpoints.
        for j in cols:
            new[j] = label
    # Canonicalise labels by first occurrence.
    mapping = {}
    canon = []
    for v in new:
        if v == -1:
            canon.append(-1)
        else:
            if v not in mapping:
                mapping[v] = len(mapping)
            canon.append(mapping[v])
    return tuple(canon), closed


def _f(n):
    dp = {tuple([-1] * n): 1}
    trans_cache = {}
    apply_cache = {}
    for row in range(n):
        ndp = {}
        for state, count in dp.items():
            up = sum(1 << j for j in range(n) if state[j] != -1)
            if up not in trans_cache:
                trans_cache[up] = _transitions(n, up)
            for h, down in trans_cache[up]:
                if row == n - 1 and down:
                    continue
                key = (state, h, down)
                cached = apply_cache.get(key)
                if cached is None:
                    cached = _apply(n, state, h, down)
                    apply_cache[key] = cached
                ns, closed = cached
                ndp[ns] = ndp.get(ns, 0) + count * (1 << closed)
        dp = ndp
    return dp.get(tuple([-1] * n), 0)


def solve():
    return _f(10)


if __name__ == "__main__":
    print(solve())
