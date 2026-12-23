"""Problem 523: Expected number of First Sort moves for n = 30, to two decimals.
https://projecteuler.net/problem=523
Approach: Inserting an element into a sorted prefix with s smaller elements (and at least one larger) costs 2^s moves, and 0 if it is a new maximum; s is uniform, giving an exact rational sum.
"""
from fractions import Fraction


def expected(n):
    return sum(Fraction(2 ** m - 1, m + 1) for m in range(1, n))


def solve(n=30):
    value = expected(n)
    scaled = (value * 100 + Fraction(1, 2)).__floor__()
    return f"{scaled // 100}.{scaled % 100:02d}"


if __name__ == "__main__":
    print(solve())
