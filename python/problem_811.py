"""Project Euler 811: a bitwise recursion evaluated at a huge sparse index.
https://projecteuler.net/problem=811

Approach: A(n) depends only on the zero gaps between the 1-bits of n,
read from the top: if the gaps (including trailing zeros last) are
g_1, g_2, ..., then A(n) = prod_i v_i^(g_i) with
v_i = (7*5^i - 3)/4 (so v = 8, 43, 218, 1093, ...).  This follows by
induction on the recursion, appending bits from the most significant
side.  For (2^t + 1)^62 with t = 10^14 + 31 the binomial blocks
C(62, k) 2^(kt) do not overlap, so the 1-bit positions are read off the
binomial coefficients directly and the product is taken modulo
1000062031.

Answer: 327287526
"""
import math

MOD = 1_000_062_031


def solve(t=10**14 + 31, r=62):
    pos = []
    for k in range(r + 1):
        c = math.comb(r, k)
        for bit in range(c.bit_length()):
            if c >> bit & 1:
                pos.append(k * t + bit)
    pos.sort()
    gaps = [pos[i] - pos[i - 1] - 1 for i in range(len(pos) - 1, 0, -1)] + [pos[0]]
    ans = 1
    inv4 = pow(4, -1, MOD)
    for i, g in enumerate(gaps, 1):
        if g:
            v = (7 * pow(5, i, MOD) - 3) * inv4 % MOD
            ans = ans * pow(v, g, MOD) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
