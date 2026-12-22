"""Problem 399: The 100,000,000th squarefree Fibonacci number, given
by its last 16 digits and in scientific notation.
https://projecteuler.net/problem=399
Approach: Assuming Wall's conjecture as the statement permits, for a
prime p with rank of apparition z(p) in the Fibonacci sequence,
p^2 divides F_n exactly when p*z(p) divides n.  So the squarefree
Fibonacci numbers are indexed by integers avoiding a set of
forbidden divisors d_p = p*z(p).  For p <= 10^6, z(p) is found by
reducing p - (5/p) by its prime factors with fast doubling; larger
primes with d_p in range have z(p) < 140 and are recovered by
factoring the corresponding Fibonacci numbers (Pollard rho).  A
sieve over the forbidden divisors locates the target index, fast
doubling gives the last 16 digits, and Binet's formula at high
precision gives the scientific notation.
"""
import random
from math import gcd

import numpy as np
from mpmath import log10, mp, sqrt

_RNG = random.Random(12345)


def _fib_mod(n, mod):
    a, b = 0, 1
    for bit in bin(n)[2:]:
        c = a * ((2 * b - a) % mod) % mod
        d = (a * a + b * b) % mod
        if bit == "0":
            a, b = c, d
        else:
            a, b = d, (c + d) % mod
    return a


def _primes_upto(n):
    sieve = np.ones(n + 1, bool)
    sieve[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return np.flatnonzero(sieve).tolist()


def _spf_upto(n):
    spf = np.arange(n + 1, dtype=np.int32)
    for i in range(2, int(n ** 0.5) + 1):
        if spf[i] == i:
            spf[i * i::i] = np.minimum(spf[i * i::i], i)
    return spf


def _distinct_prime_factors(x, spf):
    result = []
    while x > 1:
        p = int(spf[x])
        result.append(p)
        while x % p == 0:
            x //= p
    return result


def _is_probable_prime(n):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in small:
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


def _pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        c = _RNG.randrange(1, n)
        x = y = _RNG.randrange(n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d


def _factor_rec(n, result):
    if n == 1:
        return
    if _is_probable_prime(n):
        result.append(n)
        return
    d = _pollard(n)
    _factor_rec(d, result)
    _factor_rec(n // d, result)


def _forbidden_divisors(n_max):
    p_small = min(10 ** 6, n_max)
    primes = _primes_upto(p_small)
    spf = _spf_upto(p_small + 1)
    forbidden = set()
    for p in primes:
        if p == 2:
            z = 3
        elif p == 5:
            z = 5
        else:
            z = p - (1 if p % 5 in (1, 4) else -1)
            for q in _distinct_prime_factors(z, spf):
                while z % q == 0 and _fib_mod(z // q, p) == 0:
                    z //= q
        if p * z <= n_max:
            forbidden.add(p * z)
    z_bound = n_max // p_small
    if z_bound > 1:
        fibs = [0, 1]
        for _ in range(2, z_bound):
            fibs.append(fibs[-1] + fibs[-2])
        trial = [p for p in primes if p <= 100000]
        for z in range(1, z_bound):
            n = fibs[z]
            if n <= 1:
                continue
            for p in trial:
                if p * p > n:
                    break
                while n % p == 0:
                    n //= p
            if n == 1:
                continue
            factors = []
            _factor_rec(n, factors)
            for p in set(factors):
                if p <= p_small:
                    continue
                # The rank of p divides z; reduce it exactly.
                rank, x, small_factors = z, z, []
                d = 2
                while d * d <= x:
                    if x % d == 0:
                        small_factors.append(d)
                        while x % d == 0:
                            x //= d
                    d += 1 if d == 2 else 2
                if x > 1:
                    small_factors.append(x)
                for q in small_factors:
                    while rank % q == 0 and _fib_mod(rank // q, p) == 0:
                        rank //= q
                if p * rank <= n_max:
                    forbidden.add(p * rank)
    return forbidden


def _solve_target(target):
    n_max = int(target * 1.4) + 1000
    while True:
        good = np.ones(n_max + 1, bool)
        good[0] = False
        for d in _forbidden_divisors(n_max):
            good[d::d] = False
        if int(good.sum()) >= target:
            break
        n_max = int(n_max * 1.2) + 1000
    remaining = target
    index = None
    for start in range(0, n_max + 1, 10_000_000):
        chunk = good[start:start + 10_000_000]
        count = int(chunk.sum())
        if remaining > count:
            remaining -= count
        else:
            index = start + int(np.flatnonzero(chunk)[remaining - 1])
            break
    last = _fib_mod(index, 10 ** 16)
    mp.dps = 50
    log_value = index * log10((1 + sqrt(5)) / 2) - log10(sqrt(5))
    exponent = int(mp.floor(log_value))
    mantissa = round(float(10 ** (log_value - exponent)), 1)
    if mantissa >= 10:
        mantissa /= 10
        exponent += 1
    return f"{last:016d},{mantissa:.1f}e{exponent}"


def solve():
    return _solve_target(100_000_000)


if __name__ == "__main__":
    print(solve())
