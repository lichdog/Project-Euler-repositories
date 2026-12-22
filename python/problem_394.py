"""Problem 394: Expected number of pie-eating procedures for F = 1/40.
https://projecteuler.net/problem=394
Approach: Each procedure multiplies the remaining fraction by the minimum
of two independent uniforms.  The expectation E(x) therefore satisfies an
integral equation that differentiates to x^2 E'' + 4x E' = 2, solved
in closed form with E(1)=1 and E'(1)=0.
"""
import math


def _expected(x):
    # E(x) = 7/9 + (2/3) ln x + 2/(9 x^3).
    return 7 / 9 + 2 * math.log(x) / 3 + 2 / (9 * x ** 3)


def solve():
    return f"{_expected(40):.10f}"


if __name__ == "__main__":
    print(solve())
