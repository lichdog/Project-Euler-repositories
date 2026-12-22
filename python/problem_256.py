"""Problem 256: Find the smallest room size with exactly 200 tatami-free rooms.
Approach: A room a by b (a<=b) is tatami-free exactly when b lies in one of
the gaps between the intervals k(a-1)..k(a+1) for odd a, or
k(a-1)-1..k(a+1)+1 for even a.  A segmented sieve finds sizes with enough
divisors to possibly have 200 factor pairs, which are then checked directly.
Answer: 85765680
"""
from math import isqrt

import numpy as np


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(limit + 1) if sieve[i]]


def is_free(a, b):
    if a < 7:
        return False
    k = b // (a + 1)
    for kk in range(max(1, k - 2), k + 3):
        if a & 1:
            if kk * (a + 1) < b < (kk + 1) * (a - 1):
                return True
        elif kk * (a + 1) + 1 < b < (kk + 1) * (a - 1) - 1:
            return True
    return False


def tatami_free_count(size):
    return sum(1 for a in range(1, isqrt(size) + 1)
               if size % a == 0 and is_free(a, size // a))


def solve():
    target = 200
    primes = primes_upto(100000)
    chunk = 10_000_000
    lo = 1
    while True:
        hi = lo + chunk - 1
        remaining = np.arange(lo, hi + 1, dtype=np.int64)
        divisor_count = np.ones(chunk, dtype=np.int64)
        for p in primes:
            if p * p > hi:
                break
            start = ((lo + p - 1) // p) * p - lo
            sub = remaining[start::p].copy()
            exponent = np.zeros(len(sub), dtype=np.int64)
            while True:
                mask = sub % p == 0
                if not mask.any():
                    break
                sub[mask] //= p
                exponent[mask] += 1
            remaining[start::p] = sub
            divisor_count[start::p] *= exponent + 1
        divisor_count = np.where(remaining > 1, divisor_count * 2,
                                 divisor_count)
        for index in np.flatnonzero(divisor_count >= 2 * target - 1):
            size = lo + int(index)
            if size % 2 == 0 and tatami_free_count(size) == target:
                return size
        lo = hi + 1


if __name__ == "__main__":
    print(solve())
