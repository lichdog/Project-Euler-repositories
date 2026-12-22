"""Problem 350: Counting lists with bounded gcd and lcm.
https://projecteuler.net/problem=350
Approach: Write gcd=d and lcm=d*M; for fixed M the count factorises over prime powers of M, and d can range over an interval determined by M.  Evaluate the multiplicative count for all M up to 10^6 with a sieve.
"""
import math
import numpy as np


def count_lists(G, L, N):
    mod = 101**4
    m_max = L // G
    # A[e] = (e+1)^N - 2e^N + (e-1)^N (mod 101^4)
    max_e = m_max.bit_length()
    A = [0] * (max_e + 1)
    for e in range(1, max_e + 1):
        A[e] = (pow(e + 1, N, mod) - 2 * pow(e, N, mod) + pow(e - 1, N, mod)) % mod
    h = np.ones(m_max + 1, dtype=np.int64)
    # Primes up to m_max.
    sieve = bytearray(b"\x01") * (m_max + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(m_max**0.5) + 1):
        if sieve[p]:
            sieve[p * p:m_max + 1:p] = b"\x00" * (((m_max - p * p) // p) + 1)
    primes = [i for i in range(2, m_max + 1) if sieve[i]]
    invertible = math.gcd(A[1], mod) == 1
    ratio2 = A[2] * pow(A[1], -1, mod) % mod if invertible and max_e >= 2 else 0
    for p in primes:
        if p <= 100 or not invertible:
            pe = p
            e = 1
            while pe <= m_max:
                indices = np.arange(pe, m_max + 1, pe)
                if pe * p <= m_max:
                    indices = indices[indices % (pe * p) != 0]
                h[indices] = h[indices] * A[e] % mod
                pe *= p
                e += 1
        else:
            h[p::p] = h[p::p] * A[1] % mod
            if p * p <= m_max:
                h[p * p::p * p] = h[p * p::p * p] * ratio2 % mod
    total = 0
    for M in range(1, m_max + 1):
        coeff = L // M - G + 1
        if coeff > 0:
            total = (total + int(h[M]) * (coeff % mod)) % mod
    return total


def solve():
    return count_lists(10**6, 10**12, 10**18)


if __name__ == "__main__":
    print(solve())
