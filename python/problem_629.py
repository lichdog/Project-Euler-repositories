"""Problem 629: Scatterstone Nim, g(200) modulo 10^9+7.
https://projecteuler.net/problem=629
Approach: A position is winning iff the xor of the Grundy numbers of its
piles is nonzero.  For k=2 the Grundy number is the parity of the pile
size; for every k>=4 it is pile size minus one (induction on the splits
into at most four parts already realises every smaller xor value, and no
split realises size-1).  Only k=3 needs a direct Grundy computation, done
with pair-split xor sets.  Partitions of 200 are then counted by xor value
with a knapsack DP for each of the three Grundy patterns.
"""
import numpy as np

MOD = 1_000_000_007
XOR_SIZE = 256


def grundy_k3(n):
    g = [0] * (n + 1)
    pair_values = [None] * (n + 1)  # xor values from splitting t into 2 parts
    for s in range(2, n + 1):
        vals = np.zeros(XOR_SIZE, dtype=bool)
        for a in range(1, s):
            vals[g[a] ^ g[s - a]] = True
        for c in range(1, s - 1):
            t = s - c
            if t >= 2 and pair_values[t] is not None:
                vals[g[c] ^ pair_values[t]] = True
        mex = 0
        while vals[mex]:
            mex += 1
        g[s] = mex
        pair_values[s] = np.array(
            sorted({g[a] ^ g[s - a] for a in range(1, s)}), dtype=np.int64
        )
    return g


def winning_partitions(n, g):
    """Number of partitions of n whose pile Grundy xor is nonzero."""
    # dp[total, xor]
    dp = np.zeros((n + 1, XOR_SIZE), dtype=np.int64)
    dp[0, 0] = 1
    xor_index = np.arange(XOR_SIZE)
    for s in range(1, n + 1):
        perm = xor_index ^ g[s]
        for total in range(s, n + 1):
            dp[total] = (dp[total] + dp[total - s][perm]) % MOD
    total_partitions = int(dp[n].sum() % MOD)
    return (total_partitions - int(dp[n, 0])) % MOD


def f(n, k):
    if k == 2:
        g = [0] + [1 if s % 2 == 0 else 0 for s in range(1, n + 1)]
    elif k == 3:
        g = grundy_k3(n)
    else:
        g = [0] + [s - 1 for s in range(1, n + 1)]
    return winning_partitions(n, g)


def g_sum(n):
    if n < 2:
        return 0
    total = f(n, 2)
    if n >= 3:
        total += f(n, 3)
    if n >= 4:
        total += (n - 3) * f(n, 4)  # k = 4..n all share Grundy s-1
    return total % MOD


def solve():
    return g_sum(200)


if __name__ == "__main__":
    print(solve())
