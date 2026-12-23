"""Problem 687: Shuffling Cards.
https://projecteuler.net/problem=687
Approach: Let X be the number of perfect ranks. Compute the binomial moments
a_k = E[C(X, k)] = C(13, k) * P(k specified ranks are all perfect). For one
specified rank, inclusion-exclusion over the bonds between its four cards:
if the rank is split into b ordered blocks there are C(3, b-1) 4! / b!
bond sets. A polynomial DP over the total number of blocks B gives the
favourable count sum_B coeff_B (B + 4(13-k))! out of 52!. Binomial inversion
recovers the exact distribution of X as fractions, and the probabilities for
prime values are added.
"""

import math
from fractions import Fraction

# Per-rank block polynomial coefficients for b = 1..4 blocks:
# (-1)^(4-b) * C(3, b-1) * 4! / b!.
BLOCK_COEFF = [None, -24, 36, -12, 1]


def binomial_moments():
    moments = []
    for k in range(14):
        poly = [Fraction(0)] * (4 * k + 1)
        poly[0] = Fraction(1)
        for _ in range(k):
            new = [Fraction(0)] * (4 * k + 1)
            for i, coeff in enumerate(poly):
                if coeff:
                    for b in range(1, 5):
                        new[i + b] += coeff * BLOCK_COEFF[b]
            poly = new
        favourable = sum(
            poly[blocks] * math.factorial(blocks + 4 * (13 - k))
            for blocks in range(len(poly))
        )
        moments.append(math.comb(13, k) * favourable / math.factorial(52))
    return moments


def solve():
    moments = binomial_moments()
    distribution = []
    for j in range(14):
        prob = sum(
            (-1) ** (k - j) * math.comb(k, j) * moments[k]
            for k in range(j, 14)
        )
        distribution.append(prob)
    answer = sum(distribution[j] for j in (2, 3, 5, 7, 11, 13))
    return f"{float(answer):.10f}"


if __name__ == "__main__":
    print(solve())
