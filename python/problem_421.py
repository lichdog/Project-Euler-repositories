"""Problem 421: Prime factors up to 10^8 of n^15+1, summed over n up to 10^11.
https://projecteuler.net/problem=421
Approach: Swap the sum over primes p <= 10^8.  Modulo an odd prime p the
equation x^15 = -1 has exactly g=gcd(15,p-1) solutions, namely -zeta for
zeta running over the g-th roots of unity; counting n in each residue
class and finding the roots by powering small bases gives each prime's
contribution.  Primes are split over worker processes.
"""
import os
from math import gcd, isqrt
from multiprocessing import Pool
import numpy as np

_N = None

def _chunk_sum(primes):
    N = _N
    total = 0
    for p_np in primes:
        p = int(p_np)
        if p == 2:
            total += 2 * ((N + 1) // 2)
            continue
        g = gcd(15, p - 1)
        q, rem = divmod(N, p)
        if g == 1:
            t = 1 if rem == p - 1 else 0
        elif g == 3:
            a = 2
            while True:
                omega = pow(a, (p - 1) // 3, p)
                if omega != 1:
                    break
                a += 1
            t = (rem == p - 1) + (omega + 1 <= rem) + (p - omega <= rem)
        elif g == 5:
            a = 2
            while True:
                zeta = pow(a, (p - 1) // 5, p)
                if zeta != 1:
                    break
                a += 1
            t = 0
            power = 1
            for _ in range(5):
                if p - power <= rem:
                    t += 1
                power = power * zeta % p
        else:  # g == 15
            a = 2
            while True:
                xi = pow(a, (p - 1) // 15, p)
                if pow(xi, 3, p) != 1 and pow(xi, 5, p) != 1:
                    break
                a += 1
            t = 0
            power = 1
            for _ in range(15):
                if p - power <= rem:
                    t += 1
                power = power * xi % p
        total += p * (g * q + t)
    return total

def solve(N=10 ** 11, M=10 ** 8):
    global _N
    _N = N
    sieve = np.ones(M + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, isqrt(M) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.flatnonzero(sieve).astype(np.int32)
    workers = min(4, os.cpu_count() or 1)
    if workers == 1 or primes.size < 100000:
        return _chunk_sum(primes)
    chunks = np.array_split(primes, workers * 20)
    with Pool(workers) as pool:
        return sum(pool.map(_chunk_sum, chunks))

if __name__ == "__main__":
    print(solve())
