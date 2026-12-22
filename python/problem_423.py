"""Problem 423: Die sequences with at most pi(n) equal adjacencies, summed.
https://projecteuler.net/problem=423
Approach: With F(n) the count for fixed n divided by 6 and T(n) its top
binomial term, F(n+1)=6F(n)-T(n) plus T(n+1) when n+1 is prime.  Summing
this recurrence gives the total through F(L), the sum of T(i) for i<L and
the sum of T(i) over primes i<=L; factorials, inverse factorials and
powers of 5 are built by blocked prefix products with NumPy.
"""
import numpy as np
from math import isqrt

MOD = 1_000_000_007

def _prefix_products(values):
    result = values.astype(np.int64)
    block = 1 << 20
    starts = list(range(0, len(result), block))
    for s in starts:
        seg = result[s:s + block]
        offset = 1
        while offset < len(seg):
            prev = seg.copy()
            seg[offset:] = prev[offset:] * prev[:-offset] % MOD
            offset *= 2
    scale = 1
    for s in starts:
        seg = result[s:s + block]
        if scale != 1:
            seg[:] = seg * scale % MOD
        scale = scale * int(seg[-1]) % MOD
    return result

def S(L):
    # Primes up to L.
    sieve = np.ones(L + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, isqrt(L) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.flatnonzero(sieve)
    # Factorials.
    values = np.arange(L + 1, dtype=np.int64)
    values[0] = 1
    fact = _prefix_products(values).astype(np.uint32)
    del values
    # Inverse factorials from suffix products of 1..L.
    rev = np.arange(L, 0, -1, dtype=np.int64)  # L, L-1, ..., 1
    suffix_prefix = _prefix_products(rev)
    del rev
    inv_fact_L = pow(int(fact[L]), MOD - 2, MOD)
    invfact = np.empty(L + 1, dtype=np.uint32)
    invfact[L] = inv_fact_L
    chunk = 1 << 21
    for lo in range(0, L, chunk):
        hi = min(L, lo + chunk)
        seg = suffix_prefix[L - hi:L - lo][::-1]
        invfact[lo:hi] = (seg * inv_fact_L % MOD).astype(np.uint32)
    del suffix_prefix
    # Powers of 5.
    fives = np.full(L + 1, 5, dtype=np.int64)
    fives[0] = 1
    pow5 = _prefix_products(fives).astype(np.uint32)
    del fives
    # Sums of T(i) = C(i-1, pi(i)) 5^{i-1-pi(i)}.
    sum_T = 0        # i < L
    sum_T_prime = 0  # prime i <= L
    for lo in range(1, L + 1, chunk):
        hi = min(L, lo + chunk - 1)
        idx = np.arange(lo, hi + 1, dtype=np.int64)
        k = np.searchsorted(primes, idx, side='right')
        T = fact[idx - 1].astype(np.int64)
        T = T * invfact[k].astype(np.int64) % MOD
        T = T * invfact[idx - 1 - k].astype(np.int64) % MOD
        T = T * pow5[idx - 1 - k].astype(np.int64) % MOD
        if hi == L:
            sum_T = (sum_T + int(T[:-1].sum(dtype=np.int64))) % MOD
        else:
            sum_T = (sum_T + int(T.sum(dtype=np.int64))) % MOD
        sum_T_prime = (sum_T_prime
                       + int(T[sieve[idx]].sum(dtype=np.int64))) % MOD
    # F(L) = sum_{c=0}^{pi(L)} C(L-1,c) 5^{L-1-c}.
    pi_L = int(primes.size)
    F_L = 0
    for lo in range(0, pi_L + 1, chunk):
        hi = min(pi_L, lo + chunk - 1)
        c = np.arange(lo, hi + 1, dtype=np.int64)
        terms = np.full(c.shape, int(fact[L - 1]), dtype=np.int64)
        terms = terms * invfact[c].astype(np.int64) % MOD
        terms = terms * invfact[L - 1 - c].astype(np.int64) % MOD
        terms = terms * pow5[L - 1 - c].astype(np.int64) % MOD
        F_L = (F_L + int(terms.sum(dtype=np.int64))) % MOD
    # Summing F(n+1)=6F(n)-T(n)+[n+1 prime]T(n+1) for n=1..L-1 gives
    # 5*sum_{n<=L} F(n) = 6F(L) - 1 + sum_{i<L} T(i) - sum_{prime i<=L} T(i).
    sum_F = (6 * F_L - 1 + sum_T - sum_T_prime) * pow(5, MOD - 2, MOD) % MOD
    return 6 * sum_F % MOD

def solve():
    return S(50_000_000)

if __name__ == "__main__":
    print(solve())
