"""Problem 429: Sum of squares of unitary divisors of 100000000! modulo 1000000009.
https://projecteuler.net/problem=429
Approach: A unitary divisor takes each prime power in full or not at all, so the sum is a product over primes of (1 + p^(2e)), with e from Legendre's formula; primes are sieved and grouped by exponent.
"""
import numpy as np

MOD = 1_000_000_009

def _primes(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8)).astype(np.int64)

def _prod_mod(values):
    """Product of an int64 array modulo MOD, by pairwise reduction."""
    a = values % MOD
    while a.size > 1:
        if a.size % 2:
            a = np.append(a, 1)
        a = (a[0::2] * a[1::2]) % MOD
    return int(a[0]) if a.size else 1

def _pow_mod_array(base, exp):
    result = np.ones_like(base)
    b = base % MOD
    e = exp
    while e:
        if e & 1:
            result = (result * b) % MOD
        b = (b * b) % MOD
        e >>= 1
    return result

def solve(n=100_000_000):
    primes = _primes(n)
    ans = 1
    root = int(n ** 0.5)
    small = primes[primes <= root]
    for p in small:
        p = int(p)
        e = 0
        q = n
        while q:
            q //= p
            e += q
        ans = ans * (1 + pow(p, 2 * e, MOD)) % MOD
    large = primes[primes > root]
    # For p > sqrt(n), the exponent of p in n! is floor(n / p).
    e = 1
    while True:
        lo = n // (e + 1)
        hi = n // e
        if hi <= root:
            break
        seg = large[np.searchsorted(large, lo, side='right'):np.searchsorted(large, hi, side='right')]
        if seg.size:
            ans = ans * _prod_mod(1 + _pow_mod_array(seg, 2 * e)) % MOD
        e += 1
    return ans

if __name__ == "__main__":
    print(solve())
