"""Problem 270: Count maximal ways to cut an N by N square, for N=30, modulo 10^8.
Approach: Maximal cut sets are triangulations of the convex 4N-gon avoiding
the four diagonals that coincide with the square's sides.  Inclusion-exclusion
over those four diagonals expresses the count in Catalan numbers.
Answer: 39811424
"""
from math import comb


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def solve():
    n = 30
    count = (catalan(4 * n - 2)
             - 4 * catalan(n - 1) * catalan(3 * n - 1)
             + 6 * catalan(n - 1) ** 2 * catalan(2 * n)
             - 4 * catalan(n - 1) ** 3 * catalan(n + 1)
             + 2 * catalan(n - 1) ** 4)
    return count % 10 ** 8


if __name__ == "__main__":
    print(solve())
