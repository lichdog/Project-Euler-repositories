"""Problem 959: Limiting rate of new sites visited by a two-sided frog walk.
Approach: The expected increment of the visited count at step k equals, by
time reversal, the probability that the walk does not return to its start in
k steps. Averaging gives f(a,b) equal to the escape probability, i.e. the
reciprocal of the expected number of returns to 0. A return needs a multiple
of a+b steps with binomial probability, so
f(a,b) = 1 / sum_{t>=0} C((a+b)t, a t) / 2^((a+b)t).
For (89,97) the terms decay geometrically (ratio tending to about 0.84), and
the series is summed in 60-digit decimal arithmetic via the exact term ratio.
Answer: 0.857162085
Link: https://projecteuler.net/problem=959
"""
from decimal import Decimal, getcontext


def f(a, b):
    getcontext().prec = 60
    s = a + b
    term = Decimal(1)
    total = Decimal(1)
    for t in range(1000):
        ratio = Decimal(1)
        for i in range(1, s + 1):
            ratio *= s * t + i
        for i in range(1, a + 1):
            ratio /= a * t + i
        for i in range(1, b + 1):
            ratio /= b * t + i
        ratio /= Decimal(2) ** s
        term *= ratio
        total += term
        if term < Decimal("1e-55"):
            break
    return Decimal(1) / total


def solve():
    return f"{f(89, 97):.9f}"


if __name__ == "__main__":
    print(solve())
