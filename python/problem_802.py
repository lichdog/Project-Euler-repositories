"""Project Euler 802: sum of x-coordinates of periodic points of a quadratic map.
https://projecteuler.net/problem=802

Approach: for z -> z^2 - z + i*pi, the roots of f^(n)(z) = z sum to 2
(n = 1) and 2^(n-1) (n >= 2).  Mobius inversion over exact periods gives
P(N) = sum_{k<=N} mu(k) 2^floor(N/k).  A NumPy sieve computes mu up to
10^7 (small prime factors flipped out, squared factors zeroed, a leftover
cofactor above 1 is one more prime), and the sum is grouped by the value
of floor(N/k) using Mertens prefix sums.

Answer: 973873727
"""
import numpy as np

MOD = 1020340567


def solve(n=10**7):
    mu = np.ones(n + 1, dtype=np.int8)
    rem = np.arange(n + 1, dtype=np.int64)
    lim = int(n**0.5) + 1
    sieve = np.ones(lim, dtype=bool)
    sieve[:2] = False
    for i in range(2, lim):
        if sieve[i]:
            sieve[i * i :: i] = False
    for p in np.flatnonzero(sieve):
        mu[p::p] *= -1
        if p * p <= n:
            mu[p * p :: p * p] = 0
        rem[p::p] //= p
    mask = (rem > 1) & (mu != 0)
    mu[mask] *= -1
    mu[0] = 0
    mertens = np.cumsum(mu, dtype=np.int64)
    total = 0
    k = 1
    while k <= n:
        q = n // k
        k2 = n // q
        coeff = int(mertens[k2] - mertens[k - 1])
        total = (total + coeff * pow(2, q, MOD)) % MOD
        k = k2 + 1
    print(total)
    return total


if __name__ == "__main__":
    solve()
