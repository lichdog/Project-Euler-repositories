"""Problem 540: Number of primitive Pythagorean triples with hypotenuse at most 3141592653589793.
https://projecteuler.net/problem=540
Approach: Primitive triples correspond to coprime m > n of opposite parity with m^2+n^2 <= N.  Mobius inversion over the gcd (only odd d contribute, by parity) gives sum over odd d of mu(d) F(N/d^2), where F counts opposite-parity pairs in a circle; F is evaluated by a vectorised sum for small d and from a precomputed table for large d, with mu sieved in segments.
"""
from math import isqrt

import numpy as np


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def F(R):
    """Pairs x > y >= 1, x+y odd, x^2 + y^2 <= R."""
    if R < 5:
        return 0
    split = isqrt(R // 2)
    # x <= split: y ranges over 1..x-1, giving floor(x/2) choices.
    # Sum_{x=2}^{split} floor(x/2) = floor(split^2 / 4).
    total = split * split // 4
    x_max = isqrt(R - 1)
    chunk = 4_000_000
    for lo in range(split + 1, x_max + 1, chunk):
        x = np.arange(lo, min(x_max + 1, lo + chunk), dtype=np.int64)
        rest = R - x * x
        y = np.sqrt(rest.astype(np.float64)).astype(np.int64)
        # Correct float rounding.
        while True:
            too_small = (y + 1) * (y + 1) <= rest
            if not np.any(too_small):
                break
            y[too_small] += 1
        while True:
            too_big = y * y > rest
            if not np.any(too_big):
                break
            y[too_big] -= 1
        total += int(np.sum((y + 1 - (x & 1)) // 2))
    return total


def F_table(limit):
    """F(R) for all R <= limit, by counting pairs by x^2+y^2."""
    if limit < 5:
        return np.zeros(limit + 1, dtype=np.int64)
    sums = []
    for x in range(2, isqrt(limit - 1) + 1):
        y = np.arange(1 if x % 2 == 0 else 2, x, 2, dtype=np.int64)
        s = x * x + y * y
        sums.append(s[s <= limit])
    counts = np.bincount(np.concatenate(sums), minlength=limit + 1)
    return np.cumsum(counts)


def mu_segment(lo, hi, primes):
    """Mobius values for integers in [lo, hi)."""
    rem = np.arange(lo, hi, dtype=np.int64)
    mu = np.ones(hi - lo, dtype=np.int8)
    for p in primes:
        start = (-lo) % p
        idx = np.arange(start, hi - lo, p)
        if idx.size == 0:
            continue
        mu[idx] = -mu[idx]
        active, vals = idx, rem[idx]
        exponent = 0
        while active.size:
            exponent += 1
            vals = vals // p
            rem[active] = vals
            if exponent == 2:
                mu[active] = 0
            mask = vals % p == 0
            active, vals = active[mask], vals[mask]
    leftover = rem > 1
    mu[leftover] = -mu[leftover]
    return mu


def P(N):
    d_max = isqrt(N)
    split = 31_623
    primes = primes_upto(isqrt(d_max) + 1)
    total = 0
    # Small odd d: F by direct vectorised summation.
    mu_small = mu_segment(1, split + 1, primes)
    for d in range(1, split + 1, 2):
        mu = int(mu_small[d - 1])
        if mu:
            total += mu * F(N // (d * d))
    # Large odd d: F from a table (N/d^2 < N/split^2).
    table = F_table(N // (split + 1) ** 2 + 1)
    block = 4_000_000
    for lo in range(split + 1, d_max + 1, block):
        hi = min(d_max + 1, lo + block)
        mu = mu_segment(lo, hi, primes)
        d_values = np.arange(lo, hi, dtype=np.int64)
        odd = d_values % 2 == 1
        d_odd = d_values[odd]
        q = N // (d_odd * d_odd)
        total += int(np.dot(mu[odd].astype(np.int64), table[q]))
    return total


def solve():
    return P(3_141_592_653_589_793)


if __name__ == "__main__":
    print(solve())
