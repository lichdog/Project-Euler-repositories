"""Problem 388: First and last nine digits of the number of distinct lines from the origin to lattice points in a 10^10 cube.
https://projecteuler.net/problem=388
Approach: Distinct lines correspond to primitive nonnegative vectors, so
by Mobius inversion the count is sum_d mu(d) ((floor(N/d)+1)^3 - 1).
Small d are summed directly with mu sieved up to 10^7 (smallest prime
factors plus a dyadic recurrence); large d are grouped by the value of
floor(N/d), which needs Mertens values at large arguments, computed by
the Du Jiao sieve identity M(x) = 1 - sum_{l>=2} M(x//l) with grouping.
"""
import math
from functools import lru_cache

import numpy as np

LIMIT = 10 ** 7


def _mu_prefix(limit=LIMIT):
    sieve = np.ones(int(limit ** 0.5) + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, len(sieve)):
        if sieve[i]:
            sieve[i * i :: i] = False
    primes = np.flatnonzero(sieve)
    spf = np.zeros(limit + 1, dtype=np.int32)
    for p in primes[::-1]:
        spf[p::p] = p
    mu = np.zeros(limit + 1, dtype=np.int8)
    mu[1] = 1
    lo = 2
    while lo <= limit:
        hi = min(lo * 2, limit + 1)
        n = np.arange(lo, hi, dtype=np.int32)
        p = spf[lo:hi].copy()
        prime_mask = p == 0
        p[prime_mask] = n[prime_mask]
        m = n // p
        e = np.ones(len(n), dtype=np.int32)
        idx = np.flatnonzero(m % p == 0)
        while len(idx):
            e[idx] += 1
            m[idx] //= p[idx]
            idx = idx[m[idx] % p[idx] == 0]
        # mu(n) = 0 if the smallest prime factor is squared, else
        # -mu(n / p^e); m < lo, so mu[m] is already known.
        mu[lo:hi] = np.where(e >= 2, 0, -mu[m])
        lo = hi
    return mu, np.cumsum(mu, dtype=np.int64)


def _distinct_lines(n):
    mu, pref = _mu_prefix()

    @lru_cache(maxsize=None)
    def mertens(x):
        if x <= LIMIT:
            return int(pref[x])
        s = math.isqrt(x)
        q = np.unique(
            np.concatenate(
                (
                    np.arange(1, s + 1, dtype=np.int64),
                    x // np.arange(s, 0, -1, dtype=np.int64),
                )
            )
        )
        counts = x // q - np.maximum(x // (q + 1), 1)
        keep = counts > 0
        q, counts = q[keep], counts[keep]
        mq = np.empty(len(q), dtype=np.int64)
        small = q <= LIMIT
        mq[small] = pref[q[small]]
        for i in np.flatnonzero(~small):
            mq[i] = mertens(int(q[i]))
        return int(1 - np.dot(counts, mq))

    def f(q):
        return (q + 1) ** 3 - 1

    direct = min(n, 10 ** 6)
    total = 0
    for d in range(1, direct + 1):
        if mu[d]:
            total += int(mu[d]) * f(n // d)
    # Remaining d > direct: group by q = n // d.
    q_max = n // (direct + 1)
    for q in range(1, q_max + 1):
        hi = n // q
        lo = max(direct, n // (q + 1))
        if hi > lo:
            total += f(q) * (mertens(hi) - mertens(lo))
    return total


def solve():
    value = str(_distinct_lines(10 ** 10))
    return value[:9] + value[-9:]


if __name__ == "__main__":
    print(solve())
