"""Problem 339: Expected final black flock size under optimal removal of white sheep.
https://projecteuler.net/problem=339
Approach: Remove white sheep whenever they are at least as numerous as black sheep; in the black-majority region the value is obtained from binomial sums for the Polya-urn transition.
"""
import math


def expected(n):
    # G[b] = value with b black and b white sheep when removal is allowed
    # before the next bleat.  Optimal play removes one white sheep, giving
    # a black-majority state with total 2b-1; the transition value there
    # is expressed through q_b = C(2b-2,b-1)/2^(2b-2).
    G = [0.0] * (n + 1)
    q = 1.0  # b = 1
    for b in range(1, n + 1):
        if b > 1:
            q *= (2 * b - 3) / (2 * b - 2)
        ratio = 2 * q / (1 + q)
        G[b] = G[b - 1] + (2 * b - 1 - G[b - 1]) * ratio
    # First bleat from n black and n white: go to n+1 black (total 2n,
    # black-majority value) or n-1 black (then remove to equal flocks).
    # q currently is q_n; C(2n-1,n)/2^(2n-2) = q_n*(2n-1)/n.
    ratio = q * (2 * n - 1) / n
    upper = G[n] + (2 * n - G[n]) * ratio
    return (upper + G[n - 1]) / 2


def solve():
    return f"{expected(10000):.6f}"


if __name__ == "__main__":
    print(solve())
