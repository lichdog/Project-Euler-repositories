"""Problem 537: T(20000, 20000) modulo 1,004,535,809, counting tuples by prime-counting values.
https://projecteuler.net/problem=537
Approach: With c_j = #{x : pi(x) = j} (prime gaps), T(n, k) is the coefficient of z^n in A(z)^k for A(z) = sum c_j z^j; evaluate the power by formal power series logarithm/exponential with NTT multiplication modulo 479*2^21+1.
"""
from math import isqrt

import numpy as np

MOD = 1_004_535_809
ROOT = 3
_ntt_cache = {}


def _ntt(a, invert):
    n = len(a)
    if n not in _ntt_cache:
        levels = n.bit_length() - 1
        rev = np.zeros(n, dtype=np.int64)
        for i in range(n):
            rev[i] = (rev[i >> 1] >> 1) | ((i & 1) << (levels - 1)) if levels else 0
        stages = []
        length = 2
        while length <= n:
            wlen = pow(ROOT, (MOD - 1) // length, MOD)
            twiddles = np.empty(length // 2, dtype=np.int64)
            w = 1
            for j in range(length // 2):
                twiddles[j] = w
                w = w * wlen % MOD
            stages.append((length, twiddles))
            length *= 2
        _ntt_cache[n] = (rev, stages)
    rev, stages = _ntt_cache[n]
    if invert:
        a = np.concatenate([a[:1], a[:0:-1]])
    a = a[rev].copy()
    for length, twiddles in stages:
        half = length // 2
        blocks = a.reshape(-1, length)
        u = blocks[:, :half].copy()
        v = blocks[:, half:] * twiddles % MOD
        blocks[:, :half] = (u + v) % MOD
        blocks[:, half:] = (u - v) % MOD
        a = blocks.reshape(n)
    if invert:
        a = a * pow(n, -1, MOD) % MOD
    return a


def poly_mul(a, b, limit):
    size = 1
    while size < len(a) + len(b) - 1:
        size *= 2
    fa = np.zeros(size, dtype=np.int64)
    fb = np.zeros(size, dtype=np.int64)
    fa[: len(a)] = a
    fb[: len(b)] = b
    result = _ntt(_ntt(fa, False) * _ntt(fb, False) % MOD, True)
    return result[:limit]


def poly_inv(a, n):
    inv = np.array([pow(int(a[0]), -1, MOD)], dtype=np.int64)
    length = 1
    while length < n:
        nxt = min(2 * length, n)
        product = poly_mul(poly_mul(inv, inv, nxt), a[:nxt], nxt)
        new = np.zeros(nxt, dtype=np.int64)
        new[:length] = 2 * inv % MOD
        new = (new - product) % MOD
        inv = new
        length = nxt
    return inv[:n]


def poly_log(a, n):
    derivative = np.array(
        [i * int(a[i]) % MOD for i in range(1, n)], dtype=np.int64
    )
    quotient = poly_mul(derivative, poly_inv(a, n - 1), n - 1)
    result = np.zeros(n, dtype=np.int64)
    for i in range(1, n):
        result[i] = quotient[i - 1] * pow(i, -1, MOD) % MOD
    return result


def poly_exp(a, n):
    result = np.array([1], dtype=np.int64)
    length = 1
    while length < n:
        nxt = min(2 * length, n)
        padded = np.zeros(nxt, dtype=np.int64)
        padded[:length] = result
        diff = (a[:nxt] - poly_log(padded, nxt)) % MOD
        diff[0] = (diff[0] + 1) % MOD
        result = poly_mul(result, diff, nxt)
        length = nxt
    return result[:n]


def T(n, k):
    # Primes up to the (n+1)-th prime; sieve generously and extend if needed.
    limit = 300_000
    while True:
        sieve = bytearray(b"\x01") * (limit + 1)
        sieve[0:2] = b"\x00\x00"
        for i in range(2, isqrt(limit) + 1):
            if sieve[i]:
                sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
        primes = [i for i in range(2, limit + 1) if sieve[i]]
        if len(primes) > n:
            break
        limit *= 2
    # c_0 = 1 (x = 1); c_j = p_{j+1} - p_j for j >= 1 (1-indexed primes).
    coeffs = np.zeros(n + 1, dtype=np.int64)
    coeffs[0] = 1
    for j in range(1, n + 1):
        coeffs[j] = primes[j] - primes[j - 1]
    log_a = poly_log(coeffs, n + 1)
    power = poly_exp(log_a * (k % MOD) % MOD, n + 1)
    return int(power[n])


def solve():
    return T(20_000, 20_000)


if __name__ == "__main__":
    print(solve())
