"""Problem 239: Find the probability that exactly 22 of the 25 primes are displaced in a random permutation of 1 to 100, to twelve decimal places.
Approach: Exactly 22 displaced primes means exactly 3 primes are fixed. Choose those 3, then inclusion-exclusion over the remaining 22 primes to count permutations of the other 97 entries with none of them fixed; evaluate the exact fraction.
Answer: 0.001887854841
"""
import math
from fractions import Fraction

def solve():
    favourable = sum(
        (-1) ** j * math.comb(25, 3) * math.comb(22, j)
        * math.factorial(97 - j)
        for j in range(23))
    probability = Fraction(favourable, math.factorial(100))
    return f"{float(probability):.12f}"

if __name__ == "__main__":
    print(solve())
