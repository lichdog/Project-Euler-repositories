"""Problem 231: Find the sum of the prime factors, with multiplicity, of the binomial coefficient C(20000000, 15000000).
Approach: Sieve the primes up to 20000000 and get each exponent in the binomial coefficient from Legendre's formula, vectorised with NumPy; primes above 15000000 occur exactly once.
Answer: 7526965179680
"""
import numpy as np

def solve():
    n, k = 20_000_000, 15_000_000
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8)).astype(np.int64)
    total = int(primes[primes > k].sum())
    p = primes[primes <= k]
    a, b, c = n // p, k // p, (n - k) // p
    exponent = np.zeros_like(p)
    while a.any():
        exponent += a - b - c
        a //= p
        b //= p
        c //= p
    return total + int((p * exponent).sum())

if __name__ == "__main__":
    print(solve())
