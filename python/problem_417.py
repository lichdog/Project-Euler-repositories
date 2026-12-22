"""Problem 417: Sum of reciprocal cycle lengths up to 10^8.
https://projecteuler.net/problem=417
Approach: L(n) is the multiplicative order of 10 modulo n with factors
2 and 5 removed.  Orders modulo all primes up to 10^8 are computed by
reducing p-1 by its prime factors (from a smallest-prime-factor sieve).
Then n are processed in blocks: small prime powers are divided out while
accumulating the lcm of their orders, and the remaining factor is 1 or a
single large prime whose order is looked up.
"""
import os
from math import gcd, isqrt
from multiprocessing import Pool
import numpy as np

_SPF = None
_PRIME_ORDER = None
_PRIME_POWERS = None  # list of (p, p^e, order) for p <= 10^4, p != 2,5
_SMALL_PRIMES = None

def _prime_orders_chunk(primes):
    spf = _SPF
    orders = np.empty(primes.size, dtype=np.int32)
    for idx, p_np in enumerate(primes):
        p = int(p_np)
        x = p - 1
        factors = []
        while x > 1:
            q = int(spf[x]) or x
            factors.append(q)
            while x % q == 0:
                x //= q
        order = p - 1
        for q in factors:
            while order % q == 0 and pow(10, order // q, p) == 1:
                order //= q
        orders[idx] = order
    return primes, orders

def _block_sum(bounds):
    lo, hi = bounds
    rem = np.arange(lo, hi + 1, dtype=np.int32)
    order = np.ones(hi - lo + 1, dtype=np.int64)
    has_other = np.zeros(hi - lo + 1, dtype=bool)
    # Remove factors 2 and 5 (they do not affect cycle length).
    for p in (2, 5):
        q = p
        while q <= hi:
            start = ((lo + q - 1) // q) * q
            if start <= hi:
                sl = slice(start - lo, None, q)
                rem[sl] //= p
            if q > hi // p:
                break
            q *= p
    # Small prime powers: divide out and take lcm of orders.
    for p, q, ord_pp in _PRIME_POWERS:
        if q > hi and p > hi:
            continue
        start = ((lo + q - 1) // q) * q
        if start > hi:
            continue
        sl = slice(start - lo, None, q)
        rem[sl] //= p
        if q == p:
            has_other[sl] = True
        o = order[sl]
        order[sl] = o // np.gcd(o, ord_pp) * ord_pp
    # Remaining factor is 1 or a prime > 10^4.
    mask = rem > 1
    if mask.any():
        has_other[mask] = True
        large_order = _PRIME_ORDER[rem[mask]].astype(np.int64)
        o = order[mask]
        order[mask] = o // np.gcd(o, large_order) * large_order
    return int(order[has_other].sum(dtype=np.int64))

def solve(N=10 ** 8):
    global _SPF, _PRIME_ORDER, _PRIME_POWERS, _SMALL_PRIMES
    sieve = np.ones(N + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, isqrt(N) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.flatnonzero(sieve).astype(np.int32)
    del sieve
    # Smallest prime factor sieve.
    spf = np.zeros(N + 1, dtype=np.int32)
    for p_np in primes:
        p = int(p_np)
        if p * p > N:
            break
        sl = slice(p * p, None, p)
        segment = spf[sl]
        mask = segment == 0
        segment[mask] = p
        spf[sl] = segment
    _SPF = spf
    workers = min(4, os.cpu_count() or 1)
    prime_order = np.zeros(N + 1, dtype=np.int32)
    work_primes = primes[(primes != 2) & (primes != 5)]
    if workers == 1 or N < 1000000:
        _, orders = _prime_orders_chunk(work_primes)
        prime_order[work_primes] = orders
    else:
        chunks = np.array_split(work_primes, workers * 20)
        with Pool(workers) as pool:
            for chunk_primes, orders in pool.imap_unordered(
                    _prime_orders_chunk, chunks):
                prime_order[chunk_primes] = orders
    _SPF = None
    del spf
    _PRIME_ORDER = prime_order
    # Orders modulo prime powers p^e <= N for small p.
    prime_powers = []
    small_limit = min(10 ** 4, N)
    for p_np in primes:
        p = int(p_np)
        if p > small_limit:
            break
        if p in (2, 5):
            continue
        order = int(prime_order[p])
        q = p
        while q <= N:
            while pow(10, order, q) != 1:
                order *= p
            prime_powers.append((p, q, order))
            if q > N // p:
                break
            q *= p
    _PRIME_POWERS = prime_powers
    # Sum over blocks of n.  n=1 contributes 0; start blocks at 2.
    block = 2_000_000
    bounds = [(lo, min(N, lo + block - 1)) for lo in range(2, N + 1, block)]
    if workers == 1 or N < 1000000:
        return sum(_block_sum(b) for b in bounds)
    with Pool(workers) as pool:
        return sum(pool.map(_block_sum, bounds))

if __name__ == "__main__":
    print(solve())
