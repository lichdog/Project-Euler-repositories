"""Problem 407: Sum of the largest idempotents modulo n for n up to 10^7.
https://projecteuler.net/problem=407
Approach: By the Chinese remainder theorem an idempotent modulo n is
determined by choosing 0 or 1 modulo each prime power dividing n; for a
unitary divisor d of n the corresponding idempotent is d * d^{-1} mod
(n/d).  A smallest-prime-factor sieve supplies the prime-power
factorisations, and the range is split over worker processes.
"""
import os
from array import array
from multiprocessing import Pool

_SPF = None

def _build_spf(limit):
    # Smallest prime factor for composite numbers, via NumPy slices;
    # entries left at 0 are 1 or prime.
    import numpy as np
    spf = np.zeros(limit + 1, dtype=np.int32)
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == 0:
            sl = spf[i * i::i]
            mask = sl == 0
            sl[mask] = i
            spf[i * i::i] = sl
    return array('i', spf.tobytes())

def _sum_range(args):
    lo, hi = args
    spf = _SPF
    total = 0
    for n in range(max(lo, 2), hi + 1):
        x = n
        fac = []
        while x > 1:
            p = spf[x] or x
            q = p
            x //= p
            while x % p == 0:
                q *= p
                x //= p
            fac.append(q)
        if len(fac) == 1:
            total += 1
            continue
        # Unitary divisors, paired d <-> n/d whose idempotents sum to n+1,
        # so only one modular inverse per complementary pair is needed.
        subs = [1]
        for q in fac:
            subs += [s * q for s in subs]
        best = 1
        # subs[0]=1 gives idempotent 1; subs[-1]=n gives 0.  Pair up the
        # remaining divisors: d and n/d both occur in subs.
        seen = set()
        for d in subs[1:-1]:
            if d in seen:
                continue
            seen.add(d)
            seen.add(n // d)
            a = d * pow(d, -1, n // d)
            if a < n + 1 - a:
                a = n + 1 - a
            if a > best:
                best = a
        total += best
    return total

def solve(limit=10 ** 7):
    global _SPF
    _SPF = _build_spf(limit)
    # M(1) = 0, so the sum starts at n = 2.
    workers = min(4, os.cpu_count() or 1)
    if workers == 1 or limit < 100000:
        return _sum_range((2, limit))
    chunks = []
    step = limit // (workers * 20) + 1
    for lo in range(2, limit + 1, step):
        chunks.append((lo, min(limit, lo + step - 1)))
    with Pool(workers) as pool:
        return sum(pool.map(_sum_range, chunks))

if __name__ == "__main__":
    print(solve())
