"""Problem 311: Count biclinic integral quadrilaterals with sum of squared sides at most 10^10. https://projecteuler.net/problem=311
Approach: Apollonius' theorem reduces a quadrilateral to three representations of the same integer N <= 2.5*10^9 as a sum of two positive squares, so the count is the sum over N of C(r(N),3) where r(N) is the number of such representations.  Writing N as a core made of primes 1 mod 4 times a multiplier 2^a*s^2 with s composed of primes 3 mod 4, r(N) depends only on the product of (exponent+1) over the core primes and, when that product is odd, on the parity of a.  Cores are enumerated recursively, with the largest core prime summed over a prime array using NumPy and multiplier counts obtained by bisection.
Answer: 2466018557
"""
import numpy as np
from math import comb, isqrt

def _primes_1mod4(limit):
    if limit < 5:
        return np.empty(0, dtype=np.int64)
    size = (limit + 1) // 2
    sieve = bytearray(b"\x01") * size
    sieve[0] = 0
    for p in range(3, isqrt(limit) + 1, 2):
        if sieve[p // 2]:
            start = p * p // 2
            sieve[start::p] = b"\x00" * len(sieve[start::p])
    idx = np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8)[::2])
    return (4 * idx + 1).astype(np.int64)

def _count(limit):
    """Sum of C(r(N),3) for N <= limit."""
    primes = _primes_1mod4(limit // 25)
    # Multipliers 2^a * s^2, s having only prime factors 3 mod 4.
    smax = isqrt(limit)
    bad = bytearray(smax + 1)
    is_p = bytearray(b"\x01") * (smax + 1)
    is_p[:2] = b"\x00\x00"
    for p in range(2, isqrt(smax) + 1):
        if is_p[p]:
            is_p[p * p::p] = b"\x00" * len(is_p[p * p::p])
    for p in range(2, smax + 1):
        if is_p[p] and (p == 2 or p % 4 == 1):
            bad[p::p] = b"\x01" * len(bad[p::p])
    t_even, t_odd = [], []
    for s in range(1, smax + 1):
        if bad[s]:
            continue
        v, a = s * s, 0
        while v <= limit:
            (t_even if a % 2 == 0 else t_odd).append(v)
            if v > limit // 2:
                break
            v *= 2
            a += 1
    t_even = np.array(sorted(t_even), dtype=np.int64)
    t_odd = np.array(sorted(t_odd), dtype=np.int64)
    t_all = np.sort(np.concatenate([t_even, t_odd]))
    x0 = min(limit, 1000000)

    def make_table(t):
        return np.cumsum(np.bincount(t[t <= x0].astype(np.int64),
                                      minlength=x0 + 1))

    table_all = make_table(t_all)
    table_even = make_table(t_even)
    table_odd = make_table(t_odd)
    total = 0

    def f_sum(x_values, t_values, table):
        # x_values is decreasing (q increasing); split at x0.
        split = int(np.searchsorted(-x_values, -x0, side="left"))
        result = 0
        if split:
            result += int(np.sum(np.searchsorted(
                t_values, x_values[:split], side="right")))
        if split < len(x_values):
            result += int(np.sum(table[x_values[split:]]))
        return result

    def terminal(core, prod, start, b):
        """Count completions core * q^b with q the largest core prime."""
        nonlocal total
        prod2 = prod * (b + 1)
        if prod2 < 5:
            return
        qmax = int(round((limit / core) ** (1 / b))) + 2
        while core * (qmax + 1) ** b <= limit:
            qmax += 1
        while core * qmax ** b > limit:
            qmax -= 1
        hi = int(np.searchsorted(primes, qmax, side="right"))
        if hi <= start:
            return
        q = primes[start:hi]
        x_values = limit // (core * q if b == 1 else core * np.power(q, b))
        if prod2 % 2 == 0:
            coeff = comb(prod2 // 2, 3)
            if coeff:
                total += coeff * f_sum(x_values, t_all, table_all)
        else:
            coeff_even = comb((prod2 - 1) // 2, 3)
            coeff_odd = comb((prod2 + 1) // 2, 3)
            if coeff_even:
                total += coeff_even * f_sum(x_values, t_even, table_even)
            if coeff_odd:
                total += coeff_odd * f_sum(x_values, t_odd, table_odd)

    def rec(start, core, prod):
        if start >= len(primes):
            return
        b = 1
        while core * int(primes[start]) ** b <= limit:
            prod2 = prod * (b + 1)
            terminal(core, prod, start, b)
            # Extend the core by a further prime.  If the exponent product
            # is still below 5, enough further prime factors are needed
            # that the next prime must be comparatively small.
            need = (5 + prod2 - 1) // prod2 if prod2 < 5 else 1
            extra = 2 if need >= 3 else 1
            idx = start
            while idx < len(primes):
                q = int(primes[idx])
                if core * q ** (b + extra) >= limit:
                    break
                rec(idx + 1, core * q ** b, prod2)
                idx += 1
            b += 1

    rec(0, 1, 1)
    return total

def solve():
    return _count(10 ** 10 // 4)

if __name__ == "__main__":
    print(solve())
