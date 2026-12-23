"""Problem 556: Count of squarefree Gaussian integers of norm at most 10^14.
https://projecteuler.net/problem=556
Approach: Möbius inversion over the Gaussian integers gives a sum over norms m <= 10^7 with explicit multiplicative coefficients, weighted by the count of proper Gaussian integers of norm at most 10^14/m^2; small m use a vectorised lattice count and large m a precomputed table.
"""
import math

import numpy as np


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, is_p in enumerate(sieve) if is_p]


def coefficients(limit):
    """c[m] = sum of Gaussian Möbius values over proper d of norm m.

    The local factor at a rational prime p is 1-x for p=2, (1-x)^2 for
    p = 1 mod 4 (two Gaussian primes of norm p), and 1-x^2 for
    p = 3 mod 4 (one Gaussian prime of norm p^2), where x marks p^-s.
    The sieve below multiplies in these factors prime by prime.
    """
    c = np.ones(limit + 1, dtype=np.int16)
    for p in primes_upto(limit):
        if p == 2:
            c[p::p] *= -1
            if limit >= 4:
                c[4::4] = 0
        elif p % 4 == 1:
            c[p::p] *= -2
            if p * p <= limit:
                # Exponent two has factor +1 rather than -2.
                c[p * p :: p * p] //= -2
            if p**3 <= limit:
                c[p**3 :: p**3] = 0
        else:
            if p * p <= limit:
                c[p * p :: p * p] *= -1
            idx = np.arange(p, limit + 1, p)
            if p * p <= limit:
                idx = idx[idx % (p * p) != 0]
            c[idx] = 0
            if p**3 <= limit:
                c[p**3 :: p**3] = 0
    return c


def proper_count_table(limit):
    """Q[t] = #{a > 0, b >= 0 : a^2 + b^2 <= t} for t <= limit."""
    parts = []
    for a in range(1, math.isqrt(limit) + 1):
        b_max = math.isqrt(limit - a * a)
        b = np.arange(b_max + 1, dtype=np.int64)
        parts.append(a * a + b * b)
    norms = np.concatenate(parts) if parts else np.array([], dtype=np.int64)
    return np.cumsum(np.bincount(norms, minlength=limit + 1))


def proper_count(n):
    """Q[n] for large n, by summing floor(sqrt(n-a^2)) + 1 over a."""
    a = np.arange(1, math.isqrt(n) + 1, dtype=np.int64)
    rem = n - a * a
    b = np.sqrt(rem.astype(np.float64)).astype(np.int64)
    while True:
        too_low = (b + 1) * (b + 1) <= rem
        if not too_low.any():
            break
        b[too_low] += 1
    while True:
        too_high = b * b > rem
        if not too_high.any():
            break
        b[too_high] -= 1
    return int(np.sum(b + 1))


def solve(n=10**14):
    split = 10_000
    coeffs = coefficients(math.isqrt(n))
    table = proper_count_table(n // (split * split))
    total = 0
    for m in np.nonzero(coeffs[1:])[0] + 1:
        m = int(m)
        bound = n // (m * m)
        q = int(table[bound]) if m > split else proper_count(bound)
        total += int(coeffs[m]) * q
    return total


if __name__ == "__main__":
    print(solve())
