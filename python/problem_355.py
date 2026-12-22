"""Problem 355: Maximum sum of a pairwise coprime subset of {1, ..., n}.
https://projecteuler.net/problem=355
Approach: Start from 1 plus the largest prime power of each prime.  In an
optimal set every prime above sqrt(n) is either taken alone or multiplied
by a prime power of a small prime; choosing those partners is a maximum
weight assignment problem, solved with SciPy's Hungarian algorithm.
"""
import math

import numpy as np
from scipy.optimize import linear_sum_assignment


def solve(n=200000):
    sieve = np.ones(n + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i:n + 1:i] = False
    primes = np.flatnonzero(sieve)
    baseline = 1
    prime_power = {}
    for p in primes:
        p = int(p)
        value = p
        while value * p <= n:
            value *= p
        prime_power[p] = value
        baseline += value
    small = [int(p) for p in primes if p * p <= n]
    partners = np.array([int(p) for p in primes if p * p > n], dtype=np.int64)
    profit = np.zeros((len(small), len(partners)), dtype=np.int64)
    for i, p in enumerate(small):
        multiplier = p
        while multiplier * partners[0] <= n:
            count = np.searchsorted(partners, n // multiplier, side="right")
            values = partners[:count] * (multiplier - 1) - prime_power[p]
            profit[i, :count] = np.maximum(profit[i, :count], values)
            if multiplier > n // p:
                break
            multiplier *= p
    rows, cols = linear_sum_assignment(profit, maximize=True)
    gain = sum(int(profit[r, c]) for r, c in zip(rows, cols)
               if profit[r, c] > 0)
    return baseline + gain


if __name__ == "__main__":
    print(solve())
