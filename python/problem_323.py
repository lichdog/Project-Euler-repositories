"""Problem 323: Expected number of random 32-bit integers OR-ed together to reach all ones. https://projecteuler.net/problem=323
Approach: The waiting time N satisfies P(N>k) = 1-(1-2^-k)^32, and E[N] is the sum of these tail probabilities, evaluated in Decimal arithmetic.
Answer: 6.3551758451
"""
from decimal import Decimal, getcontext

def solve():
    getcontext().prec = 50
    total = Decimal(0)
    for k in range(0, 200):
        total += 1 - (1 - Decimal(2) ** (-k)) ** 32
    return f"{total:.10f}"

if __name__ == "__main__":
    print(solve())
