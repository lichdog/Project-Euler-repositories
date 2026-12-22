"""Problem 445: Sum of retraction counts of binomial coefficients C(10000000, k), modulo 1000000007.
https://projecteuler.net/problem=445
Approach: R(n) = h(n) - n with h(n) = prod_{p^e||n} (1 + p^e); walk k increasing, updating prime exponents in C(N, k) by factoring the numerator and denominator of the step ratio with a smallest-prime-factor sieve, and maintain h modulo MOD.
"""
from array import array
from math import isqrt
import numpy as np

MOD = 1_000_000_007


def _spf(n):
    spf = np.zeros(n + 1, dtype=np.int32)
    root = isqrt(n)
    sieve = bytearray(b"\x01") * (root + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, isqrt(root) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(root + 1) if sieve[i]]
    for p in primes:
        seg = spf[p::p]
        spf[p::p] = np.where(seg == 0, p, seg)
    idx = np.flatnonzero(spf == 0)
    spf[idx] = idx.astype(np.int32)
    spf[1] = 1
    return array("i", spf.tobytes()), primes, root


def solve(n=10_000_000):
    spf, primes_small, root = _spf(n)
    ratio_small = {}
    for p in primes_small:
        max_e = 0
        while p ** (max_e + 1) <= n:
            max_e += 1
        max_e += 2
        table = [[1] * (max_e + 1) for _ in range(max_e + 1)]
        for e_old in range(max_e + 1):
            denom_inv = pow(1 if e_old == 0 else 1 + pow(p, e_old, MOD), MOD - 2, MOD)
            for e_new in range(max_e + 1):
                table[e_old][e_new] = (1 if e_new == 0 else 1 + pow(p, e_new, MOD)) * denom_inv % MOD
        ratio_small[p] = table
    exp = array("i", bytes(4 * (n + 1)))
    inv_cache = {}
    h = 1
    total_h = 0
    # Symmetry C(N, k) = C(N, N-k): sum k = 1..N/2 and double.
    for k in range(1, n // 2 + 1):
        num = n - k + 1
        while num > 1:
            p = spf[num]
            cnt = 0
            while num % p == 0:
                num //= p
                cnt += 1
            e_old = exp[p]
            e_new = e_old + cnt
            exp[p] = e_new
            if p <= root:
                h = h * ratio_small[p][e_old][e_new] % MOD
            else:
                h = h * (1 + p) % MOD
        den = k
        while den > 1:
            p = spf[den]
            cnt = 0
            while den % p == 0:
                den //= p
                cnt += 1
            e_old = exp[p]
            e_new = e_old - cnt
            exp[p] = e_new
            if p <= root:
                h = h * ratio_small[p][e_old][e_new] % MOD
            else:
                inv = inv_cache.get(p)
                if inv is None:
                    inv = pow(1 + p, MOD - 2, MOD)
                    inv_cache[p] = inv
                h = h * inv % MOD
        total_h += h
        if total_h >= 1 << 62:
            total_h %= MOD
    total_h = (total_h % MOD * 2 - h) % MOD
    sum_binom = (pow(2, n, MOD) - 2) % MOD
    return (total_h - sum_binom) % MOD


if __name__ == "__main__":
    print(solve())
