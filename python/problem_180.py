"""Problem 180: Sum the distinct values of x+y+z over golden triples of order 35 and add the numerator and denominator of the total.
Approach: The defining expression factors with (x^n+y^n-z^n) as a factor, and Fermat's Last Theorem leaves only exponents 1, 2, -1 and -2; for each pair of allowed fractions compute the four candidate values of z in lowest terms and keep those that are allowed fractions.
Answer: 285196020571078987
"""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, isqrt

def reduced(num, den):
    g = gcd(num, den)
    return (num // g, den // g)

def solve():
    fracs = {reduced(a, b) for b in range(2, 36) for a in range(1, b)}
    sums = set()
    for (a, b), (c, d) in combinations_with_replacement(sorted(fracs), 2):
        candidates = [reduced(a * d + b * c, b * d), reduced(a * c, a * d + b * c)]
        r = isqrt(a * a * d * d + c * c * b * b)
        if r * r == a * a * d * d + c * c * b * b:
            candidates.append(reduced(r, b * d))
            candidates.append(reduced(a * c, r))
        for z in candidates:
            if z in fracs:
                sums.add(Fraction(a, b) + Fraction(c, d) + Fraction(*z))
    total = sum(sums, Fraction(0))
    return total.numerator + total.denominator
if __name__ == "__main__":
    print(solve())
