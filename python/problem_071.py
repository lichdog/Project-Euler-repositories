"""Numerator of the reduced fraction just left of 3/7 with denominator at
most 1,000,000.

Approach: for each denominator the best numerator below 3/7 is
floor((3d - 1)/7); keep the fraction closest to 3/7 by cross-multiplication
(the winner is automatically in lowest terms, since any common factor would
give the same value with a smaller denominator, and ties keep the first).
Answer: 428570
"""
from math import gcd


def solve():
    best_num, best_den = 0, 1
    for d in range(2, 1_000_001):
        n = (3 * d - 1) // 7
        if n * best_den > best_num * d:
            best_num, best_den = n, d
    return best_num // gcd(best_num, best_den)


if __name__ == "__main__":
    print(solve())
