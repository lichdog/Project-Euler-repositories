"""Problem 493: Expected number of distinct colours among 20 balls drawn from 10 balls in each of 7 colours.
https://projecteuler.net/problem=493
Approach: Linearity of expectation; a given colour is absent with probability C(60,20)/C(70,20), evaluated exactly with fractions.
"""
from fractions import Fraction
from math import comb


def solve():
    expected = 7 * (1 - Fraction(comb(60, 20), comb(70, 20)))
    # Round to 9 decimal places exactly.
    scaled = expected * 10**9
    rounded = (scaled.numerator * 2 + scaled.denominator) // (2 * scaled.denominator)
    return f"{rounded // 10**9}.{rounded % 10**9:09d}"


if __name__ == "__main__":
    print(solve())
