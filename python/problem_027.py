"""Problem 27: Find the product of coefficients of the quadratic that produces the most consecutive primes from n=0.
Approach: b must be prime; test each a in range and count the prime run using trial division by small primes.
Answer: -59231
"""
from math import isqrt

def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i*i:n+1:i] = b"\x00" * ((n - i*i) // i + 1)
    return [i for i, v in enumerate(sieve) if v]

SMALL = primes_upto(10000)

def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if p * p > n:
            return True
        if n % p == 0:
            return n == p
    return True

def solve():
    best_len, best_prod = 0, 0
    for b in primes_upto(1000):
        for a in range(-999, 1000):
            n = 0
            while is_prime(n * n + a * n + b):
                n += 1
            if n > best_len:
                best_len, best_prod = n, a * b
    return best_prod

if __name__ == "__main__":
    print(solve())
