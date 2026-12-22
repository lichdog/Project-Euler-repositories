"""Problem 492: Sum, over primes in an interval near 10^9, of a far term of a quadratic recurrence modulo each prime.
https://projecteuler.net/problem=492
Approach: Substituting x=6a+5 gives x -> x^2-2, so x_n is a power of a norm-one element of F_p[sqrt(13)]; reduce the exponent by the norm-one group order and exponentiate for all primes at once with NumPy.
"""
import numpy as np
from math import isqrt


def primes_in_interval(lo, hi):
    limit = isqrt(hi)
    small = bytearray(b"\x01") * (limit + 1)
    small[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if small[i]:
            small[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    sieve = bytearray(b"\x01") * (hi - lo + 1)
    for p in range(2, limit + 1):
        if not small[p]:
            continue
        start = max(p * p, ((lo + p - 1) // p) * p)
        if start <= hi:
            sieve[start - lo :: p] = b"\x00" * ((hi - start) // p + 1)
    return np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8)).astype(np.int64) + lo


def ring_mul(a1, b1, a2, b2, p):
    alpha = (a1 * a2) % p + 13 * ((b1 * b2) % p)
    beta = (a1 * b2) % p + (a2 * b1) % p
    return alpha % p, beta % p


def B(x, y, z):
    p = primes_in_interval(x, x + y)
    # Legendre symbol (13/p) = +1 iff p mod 13 is a quadratic residue mod 13.
    residues = np.isin(p % 13, [1, 3, 4, 9, 10, 12])
    order = p - np.where(residues, 1, -1)
    exponent = np.array(
        [pow(2, z - 1, int(o)) for o in order], dtype=np.int64
    )
    inv2 = (p + 1) // 2
    base_a = 11 * inv2 % p
    base_b = 3 * inv2 % p
    res_a = np.ones_like(p)
    res_b = np.zeros_like(p)
    while np.any(exponent):
        mask = (exponent & 1).astype(bool)
        if np.any(mask):
            ra, rb = ring_mul(
                res_a[mask], res_b[mask], base_a[mask], base_b[mask], p[mask]
            )
            res_a[mask] = ra
            res_b[mask] = rb
        exponent >>= 1
        if np.any(exponent):
            base_a, base_b = ring_mul(base_a, base_b, base_a, base_b, p)
    xn = (2 * res_a) % p
    total = 0
    for pi, xi in zip(p.tolist(), xn.tolist()):
        total += (xi - 5) * pow(6, -1, pi) % pi
    return total


def solve():
    return B(10**9, 10**7, 10**15)


if __name__ == "__main__":
    print(solve())
