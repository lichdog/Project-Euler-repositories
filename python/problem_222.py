"""Problem 222: Find the shortest pipe of internal radius 50mm containing balls of radii 30mm to 50mm, in micrometres.
Approach: Adjacent balls minimise axial separation when their centres sit on opposite sides of the axis, giving separation sqrt((a + b)^2 - (100 - a - b)^2) for radii a and b, achievable for all adjacent pairs by alternating sides; the best ordering is then a shortest Hamiltonian path over 21 balls, solved by Held-Karp dynamic programming over subsets grouped by size with numpy.
Answer: 1590933
"""
import itertools
import math
import numpy as np

def solve():
    radii = np.arange(30, 51, dtype=np.float64)
    n = 21
    cost = np.array([[10 * math.sqrt(2 * (a + b) - 100) if a != b else np.inf
                      for b in radii] for a in radii])
    masks = np.array([1 << i for i in range(n)], dtype=np.int32)
    dp = np.full((n, n), np.inf)
    np.fill_diagonal(dp, radii)
    index = np.empty(1 << n, dtype=np.int32)
    for k in range(1, n):
        masks_next = np.array([sum(1 << i for i in comb)
                               for comb in itertools.combinations(range(n), k + 1)],
                              dtype=np.int32)
        index[masks_next] = np.arange(len(masks_next), dtype=np.int32)
        dp_next = np.full((len(masks_next), n), np.inf)
        for nxt in range(n):
            src = np.nonzero((masks & (1 << nxt)) == 0)[0]
            cand = np.min(dp[src] + cost[:, nxt], axis=1)
            dp_next[index[masks[src] | (1 << nxt)], nxt] = cand
        masks, dp = masks_next, dp_next
    total_mm = np.min(dp[0] + radii)
    return int(round(total_mm * 1000))
if __name__ == "__main__":
    print(solve())
