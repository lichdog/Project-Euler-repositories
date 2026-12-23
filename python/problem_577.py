"""Problem 577: Sum of regular-hexagon counts in triangular lattices up to side 12345.
https://projecteuler.net/problem=577
Approach: A hexagon is determined by a parameter t and its position inside a
side-3t triangular outline, giving t * C(n-3t+2, 2) hexagons in a side-n
triangle. Summing over n first turns the inner sum into a binomial coefficient
by the hockey-stick identity.
"""
from math import comb


def hexagons(n):
    return sum(t * comb(n - 3 * t + 2, 2) for t in range(1, n // 3 + 1))


def solve(limit=12345):
    # sum_{n=3t}^{limit} C(n-3t+2, 2) = C(limit-3t+3, 3)
    return sum(t * comb(limit - 3 * t + 3, 3) for t in range(1, limit // 3 + 1))


if __name__ == "__main__":
    print(solve())
