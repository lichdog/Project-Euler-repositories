"""Problem 622: Sum of deck sizes whose riffle shuffle order is 60.
https://projecteuler.net/problem=622
Approach: In an out-shuffle of n cards, positions modulo n-1 are doubled,
so the order is the multiplicative order of 2 modulo n-1. Thus n-1 must
divide 2^60-1 but not 2^30-1, 2^20-1 or 2^12-1. The divisors are
enumerated from a Pollard-rho factorisation of 2^60-1.
"""
import math
import random


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    # Deterministic for 64-bit integers.
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard_rho(n, rng):
    if n % 2 == 0:
        return 2
    while True:
        x = rng.randrange(n)
        c = rng.randrange(1, n)
        y, d = x, 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def _factor(n, rng, out):
    if n == 1:
        return
    if _is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = _pollard_rho(n, rng)
    _factor(d, rng, out)
    _factor(n // d, rng, out)


def sum_with_order(k):
    factors = {}
    _factor(2**k - 1, random.Random(12345), factors)
    divisors = [1]
    for p, e in factors.items():
        divisors = [d * p**i for d in divisors for i in range(e + 1)]
    # Prime divisors of k, for the exact-order test.
    prime_divisors = set()
    m = k
    d = 2
    while d * d <= m:
        while m % d == 0:
            prime_divisors.add(d)
            m //= d
        d += 1
    if m > 1:
        prime_divisors.add(m)
    total = 0
    for m in divisors:
        if all((2 ** (k // r) - 1) % m != 0 for r in prime_divisors):
            total += m + 1
    return total


def solve():
    return sum_with_order(60)


if __name__ == "__main__":
    print(solve())
