"""Problem 530: Summatory function of f(n) = sum over divisors d of gcd(d, n/d), at 10^15.
https://projecteuler.net/problem=530
Approach: Writing divisor pairs with gcd g and applying Mobius inversion over coprime pairs collapses the summatory function to sum_t phi(t) D(N/t^2), where D is the divisor summatory function; phi is sieved in segments and D is evaluated by the hyperbola method or a precomputed table.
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


def divisor_summatory(m):
    """D(m) = sum_{i=1}^m floor(m/i), by the hyperbola identity."""
    root = isqrt(m)
    total = 0
    chunk = 4_000_000
    for lo in range(1, root + 1, chunk):
        i = np.arange(lo, min(root + 1, lo + chunk), dtype=np.int64)
        total += int(np.sum(m // i))
    return 2 * total - root * root


def divisor_summatory_table(limit):
    """D(m) for all m <= limit, via segmented factorisation for tau."""
    rem = np.arange(limit + 1, dtype=np.int64)
    tau = np.ones(limit + 1, dtype=np.int64)
    tau[0] = 0
    for p in primes_upto(isqrt(limit) + 1):
        idx = np.arange(p, limit + 1, p)
        active, vals = idx, rem[idx]
        exponent = np.zeros(idx.size, dtype=np.int64)
        active_pos = np.arange(idx.size)
        while active.size:
            exponent[active_pos] += 1
            vals = vals // p
            rem[active] = vals
            mask = vals % p == 0
            active, vals, active_pos = active[mask], vals[mask], active_pos[mask]
        tau[idx] *= exponent + 1
    tau[1] = 1
    # A remaining factor > 1 is prime, contributing a factor 2 to tau,
    # except where it was already the whole number handled above.
    leftover = rem > 1
    leftover[1] = False
    tau[leftover] *= 2
    return np.cumsum(tau)


def F(N):
    t_max = isqrt(N)
    split = 31_623  # N / split^2 < 10^6
    table_limit = N // (split + 1) ** 2 + 1
    table = divisor_summatory_table(table_limit)

    # Small t: phi by a plain sieve, D by the hyperbola method.
    phi_small = list(range(split + 1))
    for p in primes_upto(split):
        for multiple in range(p, split + 1, p):
            phi_small[multiple] -= phi_small[multiple] // p
    total = 0
    for t in range(1, split + 1):
        total += phi_small[t] * divisor_summatory(N // (t * t))

    # Large t: phi in segments, D from the table.
    primes = primes_upto(isqrt(t_max) + 1)
    block = 2_000_000
    for lo in range(split + 1, t_max + 1, block):
        hi = min(t_max + 1, lo + block)
        rem = np.arange(lo, hi, dtype=np.int64)
        phi = rem.copy()
        for p in primes:
            start = (-lo) % p
            idx = np.arange(start, hi - lo, p)
            if idx.size == 0:
                continue
            phi[idx] -= phi[idx] // p
            active, vals = idx, rem[idx]
            while active.size:
                vals = vals // p
                rem[active] = vals
                mask = vals % p == 0
                active, vals = active[mask], vals[mask]
        leftover = rem > 1
        phi[leftover] -= phi[leftover] // rem[leftover]
        t_values = np.arange(lo, hi, dtype=np.int64)
        q = N // (t_values * t_values)
        total += int(np.sum(phi * table[q]))
    return total


def solve():
    return F(10**15)


if __name__ == "__main__":
    print(solve())
