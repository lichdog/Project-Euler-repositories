"""Problem 519: Tricoloured coin fountains with 20000 coins, last nine digits.
https://projecteuler.net/problem=519
Approach: A fountain is encoded by its column heights read from the right: they start at 1, rise by at most 1 per column, and may drop freely.  Given the shape, the bottom-row colouring determines all colours, and the number of bottom colourings is 3 * 2^(L-1-a), where L is the bottom length and a counts adjacent pairs of columns of height at least 2.  A DP over total coins and current height, with suffix sums over the previous height, accumulates this weight modulo 10^9.
"""
import numpy as np

MOD = 10**9


def T(n):
    # Heights above about sqrt(2n) would already need more than n coins
    # in the rising run that first reaches them.
    height = 1
    while (height + 1) * (height + 2) // 2 <= n:
        height += 1
    dp = np.zeros((n + 1, height + 2), dtype=np.int64)
    dp[1, 1] = 1
    for coins in range(1, n + 1):
        row = dp[coins]
        if not row.any():
            continue
        suffix = np.cumsum(row[::-1])[::-1] % MOD  # suffix[p] = sum_{h>=p} row[h]
        max_q = min(height, n - coins)
        if max_q < 1:
            continue
        # Append a column of height q (allowed iff previous height >= q-1).
        # The weight gains a factor 2 for the extra bottom coin, halved
        # when both columns have height at least 2.
        src = np.empty(max_q + 1, dtype=np.int64)
        src[1] = 2 * suffix[1]
        if max_q >= 2:
            src[2] = suffix[2] + 2 * row[1]
        if max_q >= 3:
            src[3:] = suffix[2:max_q]
        src %= MOD
        qs = np.arange(1, max_q + 1)
        dp[coins + qs, qs] = (dp[coins + qs, qs] + src[1:]) % MOD
    return 3 * int(dp[n].sum() % MOD) % MOD


def solve(n=20000):
    return T(n)


if __name__ == "__main__":
    print(solve())
