"""Problem 443: The GCD sequence g(n) = g(n-1) + gcd(n, g(n-1)) at n = 10^15, starting from g(4) = 13.
https://projecteuler.net/problem=443
Approach: Between jumps the difference g(n) - n is constant and increments are 1; the next jump is at the smallest index sharing a prime factor with (difference - 1), found by factoring that difference with Pollard's rho.
"""
import random
from math import gcd

def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def _pollard(n):
    if n % 2 == 0:
        return 2
    rng = random.Random(n)
    while True:
        x = rng.randrange(n)
        c = rng.randrange(1, n)
        y, d = x, 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d

def _prime_factors(n, out):
    if n == 1:
        return
    if _is_prime(n):
        out.add(n)
        return
    d = _pollard(n)
    _prime_factors(d, out)
    _prime_factors(n // d, out)

def g_value(target):
    n, g = 4, 13
    while n < target:
        diff = g - n
        factors = set()
        _prime_factors(diff - 1, factors)
        m = min((n // p + 1) * p for p in factors)
        if m > target:
            return g + (target - n)
        g += m - 1 - n
        n = m - 1
        g += gcd(m, g)
        n = m
    return g

def solve():
    return g_value(10 ** 15)

if __name__ == "__main__":
    print(solve())
