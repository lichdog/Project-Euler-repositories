"""Problem 697: Randomly Decaying Sequence.
https://projecteuler.net/problem=697
Approach: -log U_i is exponential with mean 1, so the sum of n of them is
Gamma(n, 1). The condition P(c * prod U_i < 1) = 0.25 says log c is the
75th percentile of Gamma(n, 1) with n = 10^7; scipy's gamma quantile gives
it directly, and dividing by log(10) yields log10(c).
"""

import math

from scipy.stats import gamma


def solve(n=10_000_000):
    quantile = gamma.ppf(0.75, n)
    return f"{quantile / math.log(10.0):.2f}"


if __name__ == "__main__":
    print(solve())
