"""Problem 527: Expected guesses for randomized versus standard binary search at n = 10^10.
https://projecteuler.net/problem=527
Approach: The randomized search is a random binary search tree, with mean depth 2(1+1/n)H_n - 3; H_n is evaluated by Euler-Maclaurin in Decimal, and the deterministic search depth is summed by memoised interval splitting.
"""
from decimal import Decimal, getcontext
from functools import lru_cache

GAMMA = Decimal(
    "0.577215664901532860606512090082402431042159335939923598805767234884863"
)


@lru_cache(maxsize=None)
def depth_sum(n):
    """Sum of guess counts over all targets in an interval of size n."""
    if n == 0:
        return 0
    left = (n - 1) // 2
    right = n - 1 - left
    return n + depth_sum(left) + depth_sum(right)


def harmonic(n):
    getcontext().prec = 60
    x = Decimal(n)
    return (
        x.ln()
        + GAMMA
        + 1 / (2 * x)
        - 1 / (12 * x * x)
        + 1 / (120 * x**4)
        - 1 / (252 * x**6)
    )


def solve(n=10**10):
    getcontext().prec = 60
    random_mean = 2 * (1 + Decimal(1) / n) * harmonic(n) - 3
    standard_mean = Decimal(depth_sum(n)) / n
    return f"{random_mean - standard_mean:.8f}"


if __name__ == "__main__":
    print(solve())
