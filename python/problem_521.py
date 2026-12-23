"""Problem 521: Sum of smallest prime factors up to 10^11, modulo 10^9.
https://projecteuler.net/problem=521
Approach: For a prime p <= sqrt(N), the count of n <= N with smallest prime factor p is the count of integers up to N/p coprime to all smaller primes.  A Min_25 sieve maintains these rough-number counts, prime counts, and prime sums (the last modulo 10^9) at all values N//i; primes above sqrt(N) contribute themselves.
"""
import math

import numpy as np

MOD = 10**9


def S(N):
    root = math.isqrt(N)
    sieve = bytearray(b"\x01") * (root + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(root ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((root - i * i) // i + 1)
    primes = [i for i in range(2, root + 1) if sieve[i]]
    prime_sum_small = np.zeros(root + 1, dtype=np.int64)
    running = 0
    for i in range(root + 1):
        if sieve[i]:
            running = (running + i) % MOD
        prime_sum_small[i] = running

    idx = np.arange(root + 1, dtype=np.int64)
    # Arrays indexed by x (small) and by i with value N//i (large):
    # G = rough-number count, P = prime count, PS = prime sum mod MOD.
    small_G = idx.copy()
    large_G = np.where(idx > 0, N // np.maximum(idx, 1), 0).astype(np.int64)
    small_P = np.maximum(idx - 1, 0)
    large_P = np.maximum(large_G - 1, 0)

    def tri(v):
        return (v * (v + 1) // 2 - 1) % MOD

    small_PS = np.array([tri(i) for i in range(root + 1)], dtype=np.int64)
    large_PS = np.array([tri(int(v)) if i else 0
                         for i, v in enumerate(large_G)], dtype=np.int64)

    total = 0
    for a, p in enumerate(primes, start=1):
        x = N // p
        if x >= p * p:
            count = int(large_G[p])
        else:
            # Rough count below p^2 is 1 plus the primes in [p, x].
            px = int(small_P[x]) if x <= root else int(large_P[p])
            count = 1 + px - (a - 1)
        total = (total + p * count) % MOD
        if p * p > N:
            continue
        imax = min(root, N // (p * p))
        if imax >= 1:
            i = np.arange(1, imax + 1, dtype=np.int64)
            ip = i * p
            src_G = np.empty(imax, dtype=np.int64)
            src_P = np.empty(imax, dtype=np.int64)
            src_PS = np.empty(imax, dtype=np.int64)
            mask = ip <= root
            src_G[mask] = large_G[ip[mask]]
            src_P[mask] = large_P[ip[mask]]
            src_PS[mask] = large_PS[ip[mask]]
            if not mask.all():
                y = N // ip[~mask]
                src_G[~mask] = small_G[y]
                src_P[~mask] = small_P[y]
                src_PS[~mask] = small_PS[y]
            corrected = np.where(N // ip < p * p, 1 + src_P - (a - 1), src_G)
            large_G[1:imax + 1] -= corrected
            large_P[1:imax + 1] -= src_P - (a - 1)
            large_PS[1:imax + 1] = (large_PS[1:imax + 1]
                                    - p * ((src_PS - prime_sum_small[p - 1]) % MOD)) % MOD
        if p * p <= root:
            xx = np.arange(p * p, root + 1, dtype=np.int64)
            y = xx // p
            src_G, src_P, src_PS = small_G[y], small_P[y], small_PS[y]
            corrected = np.where(y < p * p, 1 + src_P - (a - 1), src_G)
            small_G[p * p:] -= corrected
            small_P[p * p:] -= src_P - (a - 1)
            small_PS[p * p:] = (small_PS[p * p:]
                                - p * ((src_PS - prime_sum_small[p - 1]) % MOD)) % MOD
    # Primes p > sqrt(N) have smallest prime factor p themselves.
    total = (total + int(large_PS[1]) - int(prime_sum_small[root])) % MOD
    return total


def solve(N=10**11):
    return S(N)


if __name__ == "__main__":
    print(solve())
