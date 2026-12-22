"""Problem 351: Count orchard points hidden from the centre of a hexagonal lattice.
https://projecteuler.net/problem=351
Approach: A point is visible exactly when its cube coordinates are coprime, so
Mobius inversion over scalings of the hexagon counts the visible points; the
needed Mertens values come from a sieve plus the standard grouping recursion.
"""
import numpy as np
from functools import lru_cache


def _mu_sieve(limit):
    is_composite = bytearray(limit + 1)
    primes = []
    for i in range(2, limit + 1):
        if not is_composite[i]:
            primes.append(i)
            if i * i <= limit:
                is_composite[i * i:limit + 1:i] = b"\x01" * (((limit - i * i) // i) + 1)
    mu = np.ones(limit + 1, dtype=np.int8)
    mu[0] = 0
    for p in primes:
        if p > limit // 2:
            break
        mu[p::p] *= -1
        if p * p <= limit:
            mu[p * p::p * p] = 0
    mu[[p for p in primes if p > limit // 2]] = -1
    return mu


def solve(n=100_000_000):
    limit = min(n, 2_000_000)
    mertens_small = np.cumsum(_mu_sieve(limit), dtype=np.int64)

    @lru_cache(maxsize=None)
    def mertens(x):
        if x <= limit:
            return int(mertens_small[x])
        total = 1
        l = 2
        while l <= x:
            q = x // l
            r = x // q
            total -= (r - l + 1) * mertens(q)
            l = r + 1
        return total

    visible = 0
    l = 1
    while l <= n:
        m = n // l
        r = n // m
        visible += (mertens(r) - mertens(l - 1)) * 3 * m * (m + 1)
        l = r + 1
    return 3 * n * (n + 1) - visible


if __name__ == "__main__":
    print(solve())
