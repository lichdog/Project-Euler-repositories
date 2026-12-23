"""Problem 545: The 100000th k with D(k) = 20010, where D(k) is the denominator of the linear Faulhaber coefficient.
https://projecteuler.net/problem=545
Approach: The coefficient is the Bernoulli number B_k, whose denominator (von Staudt-Clausen) is the product of primes p with p-1 dividing k.  That product is 20010 = 2*3*5*23*29 exactly when k = 308t and no other prime p has p-1 dividing 308t; sieve t by small forbidden divisors and test the rest directly.
"""
from math import gcd, isqrt

SPECIAL = {2, 3, 5, 23, 29}
DIVISORS_308 = (2, 4, 14, 22, 28, 44, 154, 308, 1, 7, 11, 77)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):  # deterministic for n < 2^32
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


_forbidden_cache = {}


def forbidden(d):
    """True if some prime p outside SPECIAL has p-1 | 308d via divisor d.

    Writing p-1 = d*g with g | 308 and gcd(d, 308/g) = 1 captures exactly
    the primes for which d = (p-1)/gcd(p-1, 308), i.e. d | t is the
    condition for p-1 to divide 308t.
    """
    if d in _forbidden_cache:
        return _forbidden_cache[d]
    result = False
    for g in DIVISORS_308:
        if gcd(d, 308 // g) != 1:
            continue
        p = 1 + d * g
        if p not in SPECIAL and is_prime(p):
            result = True
            break
    _forbidden_cache[d] = result
    return result


def small_primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def divisors_above(t, threshold, primes):
    if t == 1:
        return []
    if is_prime(t):
        return [t] if t > threshold else []
    x, factors = t, []
    for p in primes:
        if p * p > x:
            break
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            factors.append((p, e))
    if x > 1:
        factors.append((x, 1))
    divisors = [1]
    for p, e in factors:
        divisors = [d * p**i for d in divisors for i in range(e + 1)]
    return [d for d in divisors if d > threshold]


def F(m):
    bound = 3_600_000
    threshold = 20_000
    while True:
        bad = bytearray(bound + 1)
        for d in range(2, threshold + 1):
            if forbidden(d):
                bad[d::d] = b"\x01" * (bound // d)
        primes = small_primes(isqrt(bound) + 1)
        count = 0
        for t in range(1, bound + 1):
            if bad[t]:
                continue
            if all(
                not forbidden(d)
                for d in divisors_above(t, threshold, primes)
            ):
                count += 1
                if count == m:
                    return 308 * t
        bound *= 2


def solve():
    return F(100_000)


if __name__ == "__main__":
    print(solve())
