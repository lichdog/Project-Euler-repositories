"""Problem 203: Sum the distinct squarefree numbers in the first 51 rows of Pascal's triangle.
Approach: Collect the distinct binomial coefficients with math.comb and keep those not divisible by any prime square.
Answer: 34029210557338
"""
from math import comb

def solve():
    values = {comb(n, k) for n in range(51) for k in range(n + 1)}
    # Prime factors of these binomial coefficients are at most 50.
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    total = 0
    for v in values:
        if all(v % (p * p) for p in primes):
            total += v
    return total
if __name__ == "__main__":
    print(solve())
