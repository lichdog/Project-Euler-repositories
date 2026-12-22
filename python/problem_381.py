"""Problem 381: Sum over primes p below 10^8 of ((p-1)!+...+(p-5)!) mod p.
https://projecteuler.net/problem=381
Approach: Wilson's theorem gives the five factorials modulo p as
-1, 1, -1/2, 1/6, -1/24, whose sum is -3/8 modulo p.  A NumPy sieve lists
the primes and the residue of -3/8 is evaluated vectorially from p mod 8.
"""
import numpy as np


def _sum_below(limit):
    sieve = np.ones(limit, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(limit ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p :: p] = False
    primes = np.flatnonzero(sieve)
    primes = primes[primes >= 5].astype(np.int64)
    # Inverse of 8 modulo p is (1 + k p)/8 with k depending on p mod 8.
    k = np.choose(primes % 8, [0, 7, 0, 5, 0, 3, 0, 1]).astype(np.int64)
    inv8 = (1 + k * primes) // 8
    return int((-3 * inv8 % primes).sum(dtype=np.int64))


def solve():
    return _sum_below(10 ** 8)


if __name__ == "__main__":
    print(solve())
