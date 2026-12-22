"""Problem 495: Number of ways to write 10000! as a product of 30 distinct positive integers, modulo 1,000,000,007.
https://projecteuler.net/problem=495
Approach: Inclusion-exclusion over equal factors reduces the count to a sum over partitions of 30; for each partition the prime-exponent contribution is a coefficient of a rational generating function, evaluated for all partitions simultaneously by its linear recurrence.
"""
import math
from collections import Counter

import numpy as np

MOD = 1_000_000_007


def partitions(k):
    result = []

    def rec(remaining, min_size, blocks):
        if remaining == 0:
            result.append(tuple(blocks))
            return
        for s in range(min_size, remaining + 1):
            blocks.append(s)
            rec(remaining - s, s, blocks)
            blocks.pop()

    rec(k, 1, [])
    return result


def W_from_exponents(exponents, k):
    parts = partitions(k)
    P = len(parts)
    denom_poly = np.zeros((P, k + 1), dtype=np.int64)
    weights = np.empty(P, dtype=np.int64)
    for idx, blocks in enumerate(parts):
        poly = [0] * (k + 1)
        poly[0] = 1
        for s in blocks:
            for i in range(k - s, -1, -1):
                poly[i + s] -= poly[i]
        denom_poly[idx] = poly
        denom = 1
        for s in blocks:
            denom *= s
        for mult in Counter(blocks).values():
            denom *= math.factorial(mult)
        weight = pow(denom, -1, MOD)
        if (k - len(blocks)) % 2:
            weight = MOD - weight
        weights[idx] = weight

    freq = Counter(exponents)
    emax = max(exponents)
    # Circular history of A_e values; Dperm[offset] holds the recurrence
    # coefficients aligned with the history rows for e % k == offset.
    dperm = np.empty((k, k, P), dtype=np.int64)
    for offset in range(k):
        for row in range(k):
            i = (offset - 1 - row) % k + 1
            dperm[offset, row] = denom_poly[:, i]
    hist = np.zeros((k, P), dtype=np.int64)
    hist[0] = 1
    product = np.ones(P, dtype=np.int64)
    for e in range(1, emax + 1):
        ae = -np.einsum("ij,ij->j", dperm[e % k], hist) % MOD
        if e in freq:
            power = np.ones(P, dtype=np.int64)
            base = ae.copy()
            f = freq[e]
            while f:
                if f & 1:
                    power = power * base % MOD
                base = base * base % MOD
                f >>= 1
            product = product * power % MOD
        hist[e % k] = ae
    return int(np.sum(weights * product % MOD) % MOD)


def factorial_exponents(n):
    is_prime = bytearray(b"\x01") * (n + 1)
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            is_prime[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    exponents = []
    for p in range(2, n + 1):
        if is_prime[p]:
            e = 0
            q = p
            while q <= n:
                e += n // q
                if q > n // p:
                    break
                q *= p
            exponents.append(e)
    return exponents


def solve():
    return W_from_exponents(factorial_exponents(10000), 30)


if __name__ == "__main__":
    print(solve())
