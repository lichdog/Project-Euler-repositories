"""Problem 389: Variance of the final total in a chain of Platonic dice throws.
https://projecteuler.net/problem=389
Approach: For a random number N of independent dice with mean mu and
variance sigma^2, the total has mean E[N]*mu and variance
E[N]*sigma^2 + Var(N)*mu^2.  Applying this stage by stage in exact
rational arithmetic gives the variance.
"""
from fractions import Fraction


def solve():
    # Start with a single 4-sided die.
    mean = Fraction(5, 2)
    var = Fraction(5, 4)
    for sides in (6, 8, 12, 20):
        mu = Fraction(sides + 1, 2)
        sigma2 = Fraction(sides * sides - 1, 12)
        var = mean * sigma2 + var * mu * mu
        mean = mean * mu
    return f"{float(var):.4f}"


if __name__ == "__main__":
    print(solve())
