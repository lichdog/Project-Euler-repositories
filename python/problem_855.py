"""Project Euler 855: Delphi Paper.
https://projecteuler.net/problem=855

Summary: value of the optimal cutting/choosing game on a 5 by 8 grid.
Approach: for one dimension with remaining counts r_i, optimal play gives
prod(r_i!)/(sum r_i)!: Alex equalises x_i*V(r-e_i), and the factorial ratio
satisfies that recurrence.  Alex guarantees the product of the row and column
values by playing the two one-dimensional strategies independently; Bianca
guarantees no more by always choosing a remaining cell whose row/column
fractions are at most the corresponding remaining-count proportions (a
layer-cake averaging argument over the remaining bipartite graph).  Hence
S(a,b)=(b!)^a (a!)^b/((ab)!)^2, matching S(2,2)=1/36 and S(2,3)=1/1800.
Answer: 6.8827571976e-57
"""

import math
from decimal import Decimal, getcontext
from fractions import Fraction


def solve():
    a, b = 5, 8
    value = Fraction(math.factorial(b) ** a * math.factorial(a) ** b,
                     math.factorial(a * b) ** 2)
    getcontext().prec = 50
    dec = Decimal(value.numerator) / Decimal(value.denominator)
    ans = f"{dec:.10e}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
