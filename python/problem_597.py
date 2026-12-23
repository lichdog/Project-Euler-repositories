"""Problem 597: Probability that the Torpids reordering of 13 boats is an even permutation.
https://projecteuler.net/problem=597
Approach: Boat i has relative slowness exponential with rate t-i, where
t = L/40 + 1. The boat minimising this quantity is a barrier: boats behind it
all finish ahead of it, boats ahead are unaffected, and the two groups evolve
independently (the rear group with t replaced by the barrier's index). This
gives a recursion for the expected sign of the permutation on an interval,
evaluated exactly with fractions; the answer is (1 + sign) / 2.
"""
from fractions import Fraction
from functools import lru_cache


def probability_even(n, length):
    @lru_cache(maxsize=None)
    def expected_sign(lo, hi, t):
        if lo >= hi:
            return Fraction(1)
        total_rate = sum(t - i for i in range(lo, hi + 1))
        result = Fraction(0)
        for m in range(lo, hi + 1):
            result += (
                Fraction(t - m, total_rate)
                * (-1) ** (m - lo)
                * expected_sign(lo, m - 1, m)
                * expected_sign(m + 1, hi, t)
            )
        return result

    return (1 + expected_sign(1, n, length // 40 + 1)) / 2


def solve():
    return f"{float(probability_even(13, 1800)):.10f}"


if __name__ == "__main__":
    print(solve())
