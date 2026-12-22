"""Problem 307: Probability that some chip gets at least three of 20000 defects among 10^6 chips. https://projecteuler.net/problem=307
Approach: Sum the occupancy probabilities for chips receiving at most two defects, grouped by the number of chips receiving exactly two; consecutive terms have a simple ratio, and Decimal arithmetic keeps the rounding safe.
Answer: 0.7311720251
"""
from decimal import Decimal, getcontext

def solve():
    getcontext().prec = 50
    k, n = 20000, 1000000
    # Term for b = 0: falling factorial n*(n-1)*...*(n-k+1) / n^k.
    term = Decimal(1)
    for i in range(k):
        term *= Decimal(n - i) / Decimal(n)
    total = term
    for b in range(k // 2):
        a = k - 2 * b
        # Ratio of the (b+1)-term to the b-term.
        term *= Decimal(a * (a - 1)) / Decimal(2 * (b + 1) * (n - k + b + 1))
        total += term
    return f"{1 - total:.10f}"

if __name__ == "__main__":
    print(solve())
