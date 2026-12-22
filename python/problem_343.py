"""Problem 343: Sum of terminal values of fractional sequences at cubes.
https://projecteuler.net/problem=343
Approach: The terminal value for k is one less than the largest prime factor of k+1; factor k^3+1=(k+1)(k^2-k+1) for all k by sieving prime divisors of the quadratic factor.
"""
import numpy as np


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n**0.5) + 1):
        if sieve[p]:
            sieve[p * p:n + 1:p] = b"\x00" * (((n - p * p) // p) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def solve(limit=2_000_000):
    primes = primes_upto(limit)
    # Largest prime factor of k+1.
    lpf_small = np.ones(limit + 2, dtype=np.int64)
    for p in primes:
        lpf_small[p::p] = p
    k = np.arange(1, limit + 1, dtype=np.int64)
    quad = k * k - k + 1
    lpf_quad = np.ones(limit, dtype=np.int64)
    for p in primes:
        if p == 3:
            roots = [2]
        elif p % 6 == 1:
            # Primitive cube root of unity modulo p; roots of x^2-x+1
            # are -omega and -omega^2.
            omega = 1
            a = 2
            while omega == 1:
                omega = pow(a, (p - 1) // 3, p)
                a += 1
            roots = [(-omega) % p, (-omega * omega) % p]
        else:
            continue
        for root in roots:
            first = root if root != 0 else p
            if first > limit:
                continue
            idx = slice(first - 1, limit, p)
            quad[idx] //= p
            lpf_quad[idx] = p
            while True:
                divisible = quad[idx] % p == 0
                if not divisible.any():
                    break
                positions = np.flatnonzero(divisible) * p + (first - 1)
                quad[positions] //= p
    # Any remaining factor > 1 is prime (all prime factors <= limit removed).
    lpf_quad = np.maximum(lpf_quad, quad)
    largest = np.maximum(lpf_small[2:limit + 2], lpf_quad)
    return int(np.sum(largest - 1))


if __name__ == "__main__":
    print(solve())
