"""Problem 373: Sum of integer circumradii over integer-sided triangles.
https://projecteuler.net/problem=373
Approach: Writing each side through a Gaussian integer of norm R^2 shows the
triangle count for radius R depends only on the exponents of primes
1 mod 4 in R.  Radii up to the limit are grouped by that exponent pattern
with a sieve, and each pattern is counted once via Gaussian prime exponents.
"""
import itertools
import math

import numpy as np

_PRIMES_1_MOD_4 = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101]


def _gaussian_prime(p):
    for a in range(1, math.isqrt(p) + 1):
        b2 = p - a * a
        b = math.isqrt(b2)
        if b * b == b2:
            return (a, b)
    raise ValueError(p)


def _mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def _triangle_count(exponents):
    """Unordered integer triangles with given 1-mod-4 prime exponents."""
    if not exponents:
        return 0
    choices = []
    prime_powers = []  # per prime, list over a of pi^a * conj(pi)^(2e-a)
    for p, e in zip(_PRIMES_1_MOD_4, exponents):
        pi = _gaussian_prime(p)
        conj = (pi[0], -pi[1])
        powers = [(1, 0)]
        for _ in range(2 * e):
            powers.append(_mul(powers[-1], pi))
        conj_powers = [(1, 0)]
        for _ in range(2 * e):
            conj_powers.append(_mul(conj_powers[-1], conj))
        prime_powers.append([_mul(powers[a], conj_powers[2 * e - a])
                             for a in range(2 * e + 1)])
        triples = []
        for a1 in range(2 * e + 1):
            for a2 in range(2 * e + 1):
                a3 = 3 * e - a1 - a2
                if 0 <= a3 <= 2 * e:
                    triples.append((a1, a2, a3))
        choices.append(triples)
    ordered = 0
    for combo in itertools.product(*choices):
        us = [(1, 0), (1, 0), (1, 0)]
        for idx, triple in enumerate(combo):
            for i in range(3):
                us[i] = _mul(us[i], prime_powers[idx][triple[i]])
        allowed = []
        for re, im in us:
            allow = []
            if im > 0:
                allow.append(0)
            if re > 0:
                allow.append(1)
            if im < 0:
                allow.append(2)
            if re < 0:
                allow.append(3)
            allowed.append(allow)
        for k1 in allowed[0]:
            for k2 in allowed[1]:
                if (2 - k1 - k2) % 4 in allowed[2]:
                    ordered += 1
    isosceles = 1
    for e in exponents:
        isosceles *= e if e % 2 else e + 1
    isosceles -= 1
    return (ordered + 3 * isosceles) // 6


def solve(limit=10 ** 7):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = False
    primes = np.flatnonzero(sieve)
    count_one = np.zeros(limit + 1, dtype=np.int8)
    code = np.zeros(limit + 1, dtype=np.int32)
    for p in primes:
        p = int(p)
        if p % 4 != 1:
            continue
        count_one[p::p] += 1
        if p * p <= limit:
            count_one[p * p::p * p] -= 1
    for p in primes:
        p = int(p)
        if p * p > limit:
            break
        if p % 4 != 1:
            continue
        power = p * p
        e = 2
        while power <= limit:
            code[power::power] += 4 ** (e - 2)
            if power <= limit // p:
                code[power * p::power * p] -= 4 ** (e - 2)
                power *= p
                e += 1
            else:
                break
    key = code.astype(np.int64) * 16 + count_one.astype(np.int64)
    unique, inverse = np.unique(key, return_inverse=True)
    radius_sums = np.bincount(
        inverse, weights=np.arange(limit + 1, dtype=np.float64))
    total = 0
    for idx, k in enumerate(unique):
        exponents = [1] * int(k % 16)
        remaining = int(k // 16)
        e = 2
        while remaining:
            exponents.extend([e] * (remaining % 4))
            remaining //= 4
            e += 1
        count = _triangle_count(tuple(sorted(exponents, reverse=True)))
        if count:
            total += int(round(radius_sums[idx])) * count
    return total


if __name__ == "__main__":
    print(solve())
