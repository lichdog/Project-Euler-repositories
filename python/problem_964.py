"""Problem 964: Probability that random reseatings realise a one-step rotation.
Approach: Each round's permutation distribution is conjugation-invariant, so
it acts as a scalar on each irreducible representation of S_N, where
N=k(k-1)/2+1. Only hook partitions have nonzero character on the target
N-cycle. For the hook indexed by j, the round-i scalar is
C(N-i,j)/C(N-1,j) when i<=N-j and 0 otherwise (dimension of invariants under
the subgroup permuting the i chosen chairs, via the horizontal-strip rule).
Fourier inversion at the specific target cycle gives
P(k) = (1/N!) sum_j (-1)^j C(N-1,j) prod_i alpha_i(j),
evaluated exactly as a Fraction for k=7 (N=22) and formatted in scientific
notation with ten digits after the decimal point.
Answer: 4.7126135532e-29
Link: https://projecteuler.net/problem=964
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, factorial


def P(k):
    n = k * (k - 1) // 2 + 1
    total = Fraction(0)
    for j in range(n - k + 1):
        term = Fraction((-1) ** j * comb(n - 1, j), factorial(n))
        for i in range(1, k + 1):
            term *= Fraction(comb(n - i, j), comb(n - 1, j))
        total += term
    return total


def solve():
    getcontext().prec = 50
    p = P(7)
    value = Decimal(p.numerator) / Decimal(p.denominator)
    exponent = value.adjusted()
    mantissa = value.scaleb(-exponent)
    return f"{mantissa:.10f}e{exponent}"


if __name__ == "__main__":
    print(solve())
