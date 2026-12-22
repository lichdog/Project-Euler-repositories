"""Problem 304: Sum of Fibonacci numbers at the first 100000 primes after 10^14, modulo 1234567891011. https://projecteuler.net/problem=304
Approach: Segmented sieve finds the primes; fast doubling gives the Fibonacci pair at the first prime, and each subsequent prime is reached from the previous one with the addition formula using the small prime gap.
Answer: 283988410192
"""
import numpy as np

MOD = 1234567891011

def _primes_after(start, count):
    # Segmented sieve on [start, start + span); span is generous for the
    # prime density near 10^14 and is enlarged if ever needed.
    span = 4_000_000
    while True:
        hi = start + span
        is_p = np.ones(span, dtype=bool)
        small_limit = int(hi ** 0.5) + 1
        sieve = bytearray(b"\x01") * (small_limit + 1)
        sieve[:2] = b"\x00\x00"
        for p in range(2, int(small_limit ** 0.5) + 1):
            if sieve[p]:
                sieve[p * p::p] = b"\x00" * len(sieve[p * p::p])
        for p in range(2, small_limit + 1):
            if sieve[p]:
                first = max(p * p, ((start + p - 1) // p) * p)
                is_p[first - start::p] = False
        primes = np.flatnonzero(is_p) + start
        primes = primes[primes > start]
        if len(primes) >= count:
            return [int(p) for p in primes[:count]]
        span *= 2

def _fib_pair(n):
    # (F(n), F(n+1)) modulo MOD by fast doubling.
    if n == 0:
        return (0, 1)
    a, b = _fib_pair(n >> 1)
    c = a * ((2 * b - a) % MOD) % MOD
    d = (a * a + b * b) % MOD
    if n & 1:
        return (d, (c + d) % MOD)
    return (c, d)

def solve():
    primes = _primes_after(10 ** 14, 100000)
    # Fibonacci numbers up to the largest prime gap, for the addition formula.
    max_gap = max(b - a for a, b in zip(primes, primes[1:]))
    fib = [0, 1]
    for _ in range(max_gap + 1):
        fib.append((fib[-1] + fib[-2]) % MOD)
    fn, fn1 = _fib_pair(primes[0])  # F(p), F(p+1)
    total = fn
    for a, b in zip(primes, primes[1:]):
        gap = b - a
        # F(n+gap) = F(n) F(gap+1) + F(n-1) F(gap); F(n-1) = F(n+1)-F(n).
        fn, fn1 = (
            (fn * fib[gap + 1] + (fn1 - fn) * fib[gap]) % MOD,
            (fn1 * fib[gap + 1] + fn * fib[gap]) % MOD,
        )
        total = (total + fn) % MOD
    return total

if __name__ == "__main__":
    print(solve())
