"""Problem 357: Sum of integers whose divisor pairs all sum to a prime.
https://projecteuler.net/problem=357
Approach: Such an integer must be even and squarefree with n+1 prime.
Candidates are factored with a smallest-prime-factor sieve for odd numbers,
then all subset-product divisors are checked against a prime sieve.
"""
import math

import numpy as np


def solve(limit=10 ** 8):
    sieve = np.ones(limit + 2, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit + 1) + 1):
        if sieve[i]:
            sieve[i * i:limit + 2:i] = False
    primes = np.flatnonzero(sieve)
    squarefree = np.ones(limit + 1, dtype=bool)
    for p in primes:
        p = int(p)
        if p * p > limit:
            break
        squarefree[p * p::p * p] = False
    candidates = np.flatnonzero(squarefree & sieve[1:limit + 2]).astype(np.int64)
    candidates = candidates[candidates % 2 == 0]
    del squarefree
    # Divisor 2 requires 2 + n/2 prime.
    candidates = candidates[sieve[2 + candidates // 2]]

    # Smallest prime factor of odd numbers, indexed by value // 2.
    spf = np.zeros((limit + 2) // 2, dtype=np.int32)
    for p in primes[::-1]:
        p = int(p)
        if p == 2 or p * p > limit:
            continue
        spf[p // 2::p] = p
    remainder = candidates // 2
    factors = np.ones((len(candidates), 8), dtype=np.int64)
    factors[:, 0] = 2
    factor_count = np.ones(len(candidates), dtype=np.int64)
    active = np.flatnonzero(remainder > 1)
    while len(active):
        values = remainder[active]
        p = spf[values // 2].astype(np.int64)
        p = np.where(p == 0, values, p)
        factors[active, factor_count[active]] = p
        factor_count[active] += 1
        remainder[active] = values // p
        active = active[remainder[active] > 1]
    del spf

    total = 1  # n = 1
    alive = np.arange(len(candidates))
    divisors = np.ones((len(candidates), 1), dtype=np.int64)
    for j in range(8):
        finished = alive[factor_count[alive] <= j]
        if len(finished):
            total += int(candidates[finished].sum())
            keep = factor_count[alive] > j
            alive = alive[keep]
            divisors = divisors[keep]
        if len(alive) == 0:
            break
        new_divisors = divisors * factors[alive, j:j + 1]
        pair_sums = new_divisors + candidates[alive, None] // new_divisors
        ok = sieve[pair_sums].all(axis=1)
        alive = alive[ok]
        divisors = np.hstack([divisors[ok], new_divisors[ok]])
    total += int(candidates[alive].sum())
    return total


if __name__ == "__main__":
    print(solve())
