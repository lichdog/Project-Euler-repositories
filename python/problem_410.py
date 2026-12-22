"""Problem 410: Integer quadruplets defining a line tangent to a circle.
https://projecteuler.net/problem=410
Approach: Writing s=b+c and d=b-c, the tangency condition becomes
a^2(s^2-4r^2)=r^2 d^2.  Parametrising by g=gcd(a,r) and counting the
resulting factorisations, then applying Moebius inversion, reduces
F(R,X) to a sum over h <= min(R,X) involving 2^{omega_odd(h)} and the
2-adic valuation of h, evaluated in blocks with NumPy.  F is symmetric
in its arguments, so the required sum is twice F(10^8,10^9).
"""
import os
from math import isqrt
from multiprocessing import Pool
import numpy as np

_PRIMES = None

def _primes_upto(n):
    sieve = np.ones(n + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return np.flatnonzero(sieve)

def _chunk_sum(args):
    lo, hi, R, X = args
    rem = np.arange(lo, hi + 1, dtype=np.int32)
    omega = np.zeros(hi - lo + 1, dtype=np.uint8)
    for p in _PRIMES:
        p = int(p)
        if p == 2:
            continue
        q = p
        while q <= hi:
            start = ((lo + q - 1) // q) * q
            if start <= hi:
                sl = slice(start - lo, None, q)
                if q == p:
                    omega[sl] += 1
                np.floor_divide(rem[sl], p, out=rem[sl])
            if q > hi // p:
                break
            q *= p
    low = rem & -rem
    v2 = np.log2(low.astype(np.float64)).astype(np.int64)
    large = (rem >> v2) > 1
    omega = omega + large.astype(np.uint8)
    f = (1 << omega).astype(np.int64)          # 2^{omega_odd(h)}
    c = np.where(v2 == 1, 0, f * np.where(v2 == 0, 1, 2))
    coeff = np.where(v2 >= 1, 4 * f, 0)
    h = np.arange(lo, hi + 1, dtype=np.int64)
    fx = X // h
    fr = R // h
    term = 2 * c * fx * fr + coeff * ((fx + 1) // 2) * ((fr + 1) // 2)
    return int(np.sum(term, dtype=np.int64))

def F(R, X):
    global _PRIMES
    H = min(R, X)
    _PRIMES = _primes_upto(isqrt(H) + 1)
    workers = min(4, os.cpu_count() or 1)
    if workers == 1 or H < 1000000:
        return _chunk_sum((1, H, R, X))
    chunks = []
    step = H // (workers * 20) + 1
    for lo in range(1, H + 1, step):
        chunks.append((lo, min(H, lo + step - 1), R, X))
    with Pool(workers) as pool:
        return sum(pool.map(_chunk_sum, chunks))

def solve():
    return 2 * F(10 ** 8, 10 ** 9)

if __name__ == "__main__":
    print(solve())
