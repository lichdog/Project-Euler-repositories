"""Project Euler 817: smallest square whose base-p expansion contains a digit.
https://projecteuler.net/problem=817

Approach: for digit a = p - d with p = 10^9 + 7, if a is a quadratic
residue mod p (p = 3 mod 4, so the root is a^((p+1)/4)) the least root
gives the digit in the units place and beats any higher-digit
occurrence.  Otherwise the digit must sit in the p^1 place: scan
intervals [q p^2 - d p, q p^2 - d p + p - 1] for q = 1, 2, ... and test
the ceiling square root.  Summing over d = 1..10^5 gives the answer.

Answer: 93158936107011
"""
import math

P = 10**9 + 7


def _least_m(d):
    a = P - d
    if pow(a, (P - 1) // 2, P) == 1:
        r = pow(a, (P + 1) // 4, P)
        return min(r, P - r)
    q = 1
    while True:
        lo = q * P * P - d * P
        m = math.isqrt(lo)
        if m * m < lo:
            m += 1
        if m * m <= lo + P - 1:
            return m
        q += 1


def solve():
    ans = sum(_least_m(d) for d in range(1, 100001))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
