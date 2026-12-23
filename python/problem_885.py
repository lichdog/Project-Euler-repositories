"""Sum of digit-sorted values over all numbers with at most 18 digits.

https://projecteuler.net/problem=885

Approach: group numbers by the multiset of their non-zero digits,
with counts c_1..c_9 and m = sum c_i.  The sorted value f depends
only on these counts.  With z added zeroes (m + z <= n), the
number of arrangements with a non-zero first digit is
m*(m+z-1)! / (z! * prod c_i!), so summing over z gives a factor
A(m) / prod c_i! where A(m) depends only on m.  A DP over digit
values 1..9 tracks, for each m, both sum of f / prod c_i! and sum
of 1 / prod c_i! over partial count vectors; appending c copies
of digit v maps f to f*10^c + v*(111...1).  Exact rational
arithmetic (fractions) is used, then the result is reduced modulo
1123455689.  Checks: S(1) = 45 and S(5) = 1543545675.

Answer: 827850196
"""
from fractions import Fraction
from math import factorial

MOD = 1123455689


def S(n):
    # dp_f[m], dp_w[m] over processed digit values
    dp_f = [Fraction(0)] * (n + 1)
    dp_w = [Fraction(0)] * (n + 1)
    dp_w[0] = Fraction(1)
    for v in range(1, 10):
        nf = [Fraction(0)] * (n + 1)
        nw = [Fraction(0)] * (n + 1)
        for m in range(n + 1):
            if dp_w[m] == 0 and dp_f[m] == 0:
                continue
            for c in range(n - m + 1):
                inv = Fraction(1, factorial(c))
                repunit = (10**c - 1) // 9 if c else 0
                nw[m + c] += dp_w[m] * inv
                nf[m + c] += (dp_f[m] * 10**c + dp_w[m] * v * repunit) * inv
        dp_f, dp_w = nf, nw
    total = Fraction(0)
    for m in range(1, n + 1):
        a = m * sum(Fraction(factorial(m + z - 1), factorial(z))
                    for z in range(n - m + 1))
        total += a * dp_f[m]
    assert total.denominator == 1
    return total.numerator


def solve():
    assert S(1) == 45
    assert S(5) == 1543545675
    return S(18) % MOD


if __name__ == "__main__":
    print(solve())
