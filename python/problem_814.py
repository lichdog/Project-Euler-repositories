"""Project Euler 814: looking directions with exactly half the people screaming.
https://projecteuler.net/problem=814

Approach: pair opposite people into 2n columns of two rows; the wrap
between the last and first column is twisted.  A DP over columns keeps,
for each initial boundary state and each outgoing right-pointing mask,
the number of assignments by mutual-pair score (left pairs with the
previous column plus a vertical pair).  After 2n columns the outgoing
mask, swapped between rows, must match the initial state; the score-n
entries sum to the answer modulo 998244353.

Answer: 307159326
"""
import numpy as np

MOD = 998244353


def solve(n=1000):
    cols = 2 * n
    dp = np.zeros((4, 4, n + 1), dtype=np.int64)
    for s in range(4):
        dp[s, s, 0] = 1
    trans = []
    for top in range(3):  # 0 = left, 1 = right, 2 = opposite
        for bot in range(3):
            out = (1 if top == 1 else 0) | (2 if bot == 1 else 0)
            left_mask = (1 if top == 0 else 0) | (2 if bot == 0 else 0)
            vert = 1 if top == 2 and bot == 2 else 0
            trans.append((out, left_mask, vert))
    for _ in range(cols):
        ndp = np.zeros_like(dp)
        for prev in range(4):
            for out, left_mask, vert in trans:
                inc = vert + bin(prev & left_mask).count("1")
                if inc <= n:
                    ndp[:, out, inc:] += dp[:, prev, : n + 1 - inc]
        dp = ndp % MOD
    total = 0
    for init in range(4):
        final = ((init & 1) << 1) | ((init >> 1) & 1)
        total += int(dp[init, final, n])
    ans = total % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
