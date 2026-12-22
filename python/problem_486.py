"""Problem 486: Count n up to 10^18 for which the number of binary strings of length at most n containing a long palindrome is divisible by 87654321.
https://projecteuler.net/problem=486
Approach: A 5-bit automaton shows the avoiding-string count is eventually linear with period 6; the resulting congruence is solved over one period of the power of two modulo 87654321.
"""
import numpy as np

MOD = 87654321
PERIOD = 7299372  # multiplicative order of 2 modulo MOD
# For n >= 50, if A(n) counts avoiding strings of length at most n,
# 3*A(n) = 100*n + D[n % 6].  This follows from the automaton below,
# whose state distribution becomes periodic with period 6.
D = {0: -348, 1: -352, 2: -356, 3: -360, 4: -358, 5: -350}


def avoiding_counts(limit):
    """a[L] = number of binary strings of length L with no palindromic
    substring of length 5 or 6 (hence none of length >= 5)."""
    dp = {(): 1}
    counts = [1]
    for _ in range(limit):
        ndp = {}
        for state, cnt in dp.items():
            for b in (0, 1):
                s = state + (b,)
                if len(s) >= 5 and s[-5:] == s[-5:][::-1]:
                    continue
                if len(s) >= 6 and s[-6:] == s[-6:][::-1]:
                    continue
                ns = s[-5:]
                ndp[ns] = ndp.get(ns, 0) + cnt
        dp = ndp
        counts.append(sum(dp.values()))
    return counts


def count_D(limit):
    if limit < 1:
        return 0
    # Small n directly from the automaton.
    a = avoiding_counts(60)
    cum = sum(a[1:5])
    total = 0
    small = min(limit, 49)
    for n in range(5, small + 1):
        cum += a[n]
        f = (1 << (n + 1)) - 2 - cum
        if f % MOD == 0:
            total += 1
    if limit < 50:
        return total
    # Write n = a0 + PERIOD*k with 50 <= a0 < 50+PERIOD.  Then
    # 2^(n+1) mod MOD depends only on a0, and F(n) == 0 (mod MOD) is a
    # linear congruence for k.
    a0 = np.arange(50, 50 + PERIOD, dtype=np.int64)
    # 2**a0 mod MOD by splitting the exponent into 12-bit halves.
    low = np.empty(4096, dtype=np.int64)
    low[0] = 1
    for i in range(1, 4096):
        low[i] = (low[i - 1] * 2) % MOD
    step = pow(2, 4096, MOD)
    high = np.empty(int(a0[-1]) // 4096 + 1, dtype=np.int64)
    high[0] = 1
    for i in range(1, len(high)):
        high[i] = (high[i - 1] * step) % MOD
    pow2 = low[a0 % 4096] * high[a0 // 4096] % MOD
    dvals = np.array([D[int(r)] for r in range(6)], dtype=np.int64)
    rhs = (3 * ((2 * pow2) % MOD - 2) - 100 * a0 - dvals[a0 % 6]) % (3 * MOD)
    # (100*PERIOD) k == rhs (mod 3*MOD); both sides are divisible by 3.
    coeff = (100 * PERIOD // 3) % MOD
    inv = pow(coeff, -1, MOD)
    k0 = ((rhs // 3) % MOD) * inv % MOD
    kmax = (limit - a0) // PERIOD
    valid = k0 <= kmax
    total += int(np.sum(1 + (kmax[valid] - k0[valid]) // MOD))
    return total


def solve():
    return count_D(10**18)


if __name__ == "__main__":
    print(solve())
