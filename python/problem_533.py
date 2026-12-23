"""Problem 533: Last nine digits of L(20,000,000) for the Carmichael function threshold.
https://projecteuler.net/problem=533
Approach: L(n) is one more than the largest k with lambda(k) < n.  For a fixed bound L on lambda(k), the largest such k takes, for each odd prime p with p-1 dividing L, the factor p^(1+v_p(L)), plus the largest power of two allowed; maximise log k over all L < n by sieve-like accumulation, then compare top candidates exactly.
"""
from math import isqrt, log

import numpy as np


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return np.flatnonzero(np.frombuffer(bytes(sieve), dtype=np.uint8)).tolist(), sieve


def exact_k(L, is_prime, small_primes):
    """Largest k with lambda(k) dividing L."""
    # Power of two: lambda(2)=1, lambda(4)=2, lambda(2^e)=2^(e-2) for e>=3.
    v2 = (L & -L).bit_length() - 1
    result = 2 if v2 == 0 else 2 ** (v2 + 2)
    # Divisors of L via factorisation.
    x, factors = L, []
    for p in small_primes:
        if p * p > x:
            break
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            factors.append((p, e))
    if x > 1:
        factors.append((x, 1))
    divisors = [1]
    for p, e in factors:
        divisors = [d * p**i for d in divisors for i in range(e + 1)]
    factor_exp = dict(factors)
    for d in divisors:
        p = d + 1
        if p > 2 and p < len(is_prime) and is_prime[p]:
            result *= p ** (1 + factor_exp.get(p, 0))
    return result


def max_k_below(n):
    """Largest k with lambda(k) < n, i.e. max over L < n of exact_k(L)."""
    limit = n - 1
    primes, is_prime = primes_upto(limit + 1)
    log_k = np.full(limit + 1, log(2.0))  # factor 2^1 always allowed
    log_k[0] = -np.inf
    # Extra powers of two: (v2(L)+1) further factors of 2 when L is even.
    power = 2
    while power <= limit:
        log_k[power::power] += log(2.0)
        power *= 2
    log_k[2::2] += log(2.0)

    split = min(200_000, limit)
    # Odd primes p with p-1 <= split: add log p to multiples of p-1.
    for p in primes:
        if p == 2:
            continue
        if p - 1 > split:
            break
        log_k[p - 1 :: p - 1] += log(p)
    # Larger primes: L = q*(p-1) with q <= limit/split; for fixed q the
    # indices are distinct, so fancy-index addition is safe.
    if split < limit:
        large = np.array([p for p in primes if p - 1 > split], dtype=np.int64)
        log_large = np.log(large.astype(float))
        for q in range(1, limit // split + 1):
            idx = q * (large - 1)
            mask = idx <= limit
            log_k[idx[mask]] += log_large[mask]
    # Exponent boosts p^(v_p(L)): add log p to multiples of p^e (p-1).
    for p in primes:
        if p == 2 or p * (p - 1) > limit:
            if p > 2:
                break
            continue
        modulus = p * (p - 1)
        while modulus <= limit:
            log_k[modulus::modulus] += log(p)
            if modulus > limit // p:
                break
            modulus *= p

    # Compare the top candidates exactly (float errors are far below the
    # gap to the 10000th candidate).
    count = min(10_000, limit)
    top = np.argpartition(log_k, -count)[-count:]
    small_primes = [p for p in primes if p <= isqrt(limit) + 1]
    return max(exact_k(int(L), is_prime, small_primes) for L in top if L >= 1)


def solve():
    return f"{(max_k_below(20_000_000) + 1) % 10**9:09d}"


if __name__ == "__main__":
    print(solve())
