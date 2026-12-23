"""Project Euler 862: Larger Digit Permutation.
https://projecteuler.net/problem=862

Summary: sum, over 12-digit numbers, of the number of larger digit permutations.
Approach: for a fixed digit multiset with M valid permutations, the values of
T over those permutations are 0,1,...,M-1 in some order, contributing
M(M-1)/2.  Summing M and M^2 over digit-count vectors is done by a small
exact DP over digits (the zero count is handled first because of the
leading-zero factor), reproducing S(3)=1701.
Answer: 6111397420935766740
"""

import math
from fractions import Fraction


def s_value(k):
    total = Fraction(0)
    for c0 in range(k):
        # DP over the nine non-zero digits: sums of prod 1/c_i! and its square.
        dp = {0: (Fraction(1), Fraction(1))}
        for _ in range(9):
            ndp = {}
            for tot, (s1, s2) in dp.items():
                for c in range(k - c0 - tot + 1):
                    p = Fraction(1, math.factorial(c))
                    a, b = ndp.get(tot + c, (Fraction(0), Fraction(0)))
                    ndp[tot + c] = (a + s1 * p, b + s2 * p * p)
            dp = ndp
        s1, s2 = dp[k - c0]
        p0 = Fraction(1, math.factorial(c0))
        sum_m = math.factorial(k - 1) * (k - c0) * p0 * s1
        sum_m2 = math.factorial(k - 1) ** 2 * (k - c0) ** 2 * p0 ** 2 * s2
        total += (sum_m2 - sum_m) / 2
    assert total.denominator == 1
    return int(total)


def solve():
    assert s_value(3) == 1701
    ans = s_value(12)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
