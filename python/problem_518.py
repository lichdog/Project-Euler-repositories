"""Problem 518: Sum of prime triples a<b<c<=10^8 with a+1, b+1, c+1 in geometric progression.
https://projecteuler.net/problem=518
Approach: Apart from a = 2, write A=(a+1)/2 etc., so B^2 = A C.  Then A = d s^2, B = d s t, C = d t^2 with d squarefree; iterate over prime a, recover d and s from the square part of A (sieved), and test the resulting b and c for primality.
"""
import math

import numpy as np


def S(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((n - i * i) // i + 1)
    total = 0
    # a = 2: then b + 1 = 3r and c + 1 = 3r^2.
    r = 2
    while 3 * r * r - 1 <= n:
        b, c = 3 * r - 1, 3 * r * r - 1
        if sieve[b] and sieve[c]:
            total += 2 + b + c
        r += 1
    c_max = (n + 1) // 2
    # square_part[x] = product of p^floor(e/2) over p^e || x, so that
    # x = d * square_part[x]^2 with d squarefree.
    square_part = np.ones(c_max + 1, dtype=np.int32)
    for p in range(2, math.isqrt(c_max) + 1):
        if sieve[p]:
            q = p * p
            while q <= c_max:
                square_part[q::q] *= p
                if q > c_max // (p * p):
                    break
                q *= p * p
    primes = np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8)).astype(np.int64)
    primes = primes[primes > 2]
    a_values = (primes + 1) // 2
    s_values = square_part[a_values].astype(np.int64)
    d_values = a_values // (s_values * s_values)
    keep = d_values * (s_values + 1) ** 2 <= c_max
    for a, s, d in zip(primes[keep].tolist(), s_values[keep].tolist(),
                       d_values[keep].tolist()):
        t_max = math.isqrt(c_max // d)
        ds = d * s
        for t in range(s + 1, t_max + 1):
            b = 2 * ds * t - 1
            if not sieve[b]:
                continue
            c = 2 * d * t * t - 1
            if sieve[c]:
                total += a + b + c
    return total


def solve(n=10**8):
    return S(n)


if __name__ == "__main__":
    print(solve())
