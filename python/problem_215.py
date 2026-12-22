"""Problem 215: Count crack-free walls 32 wide and 10 high built from bricks of width 2 and 3.
Approach: Enumerate the row patterns as crack-position bitmasks; two rows can stack when their masks are disjoint, and dynamic programming over the 10 rows counts the walls.
Answer: 806844323190414
"""
import numpy as np

def solve():
    patterns = []
    def gen(remaining, cracks, pos):
        if remaining == 0:
            patterns.append(cracks)
            return
        for w in (2, 3):
            if w <= remaining:
                gen(remaining - w, cracks | (1 << (pos + w)) if pos + w < 32 else cracks, pos + w)
    gen(32, 0, 0)
    masks = np.array(patterns, dtype=np.int64)
    compatible = (masks[:, None] & masks[None, :]) == 0
    dp = np.ones(len(patterns), dtype=object)
    for _ in range(9):
        dp = np.array([dp[compatible[i]].sum() for i in range(len(patterns))], dtype=object)
    return int(dp.sum())
if __name__ == "__main__":
    print(solve())
