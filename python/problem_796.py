"""Expected draws to see every suit, rank and deck design.

https://projecteuler.net/problem=796

Approach: E[T] = sum_{t>=0} P(T > t), and inclusion-exclusion over the
sets of missing suits (a of 4), ranks (b of 13) and deck designs (c of
10).  The cards avoiding all of those number
M = (10-c) * ((4-a)(13-b) + 2)  (the +2 is the jokers in each remaining
deck), so the probability the first t draws avoid them is
C(M, t)/C(540, t).  Summing over t uses the identity
sum_t C(M, t)/C(N, t) = (N+1)/(N-M+1), leaving a finite alternating sum
of 770 rational terms, evaluated exactly with Fraction.

Answer: 43.20649061
"""

from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb


def expectation() -> Fraction:
    total = Fraction(0)
    for a in range(5):
        for b in range(14):
            for c in range(11):
                if a == b == c == 0:
                    continue
                M = (10 - c) * ((4 - a) * (13 - b) + 2)
                sign = -1 if (a + b + c) % 2 == 0 else 1
                term = (
                    sign
                    * comb(4, a)
                    * comb(13, b)
                    * comb(10, c)
                    * Fraction(541, 541 - M)
                )
                total += term
    return total


def solve() -> str:
    getcontext().prec = 50
    value = expectation()
    dec = Decimal(value.numerator) / Decimal(value.denominator)
    text = f"{dec:.8f}"
    print(text)
    return text


if __name__ == "__main__":
    solve()
