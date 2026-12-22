"""Problem 441: S(10^7) for inverse summation of coprime couples, to four decimal places.
https://projecteuler.net/problem=441
Approach: Swap the order of summation over coprime pairs (p, q), remove coprimality with Mobius inversion, and express the inner sums through harmonic numbers and C(M) = sum_{p+q<=M} 1/(pq) for the distinct values M = floor(N/d), all in long double.
"""
from math import isqrt
import numpy as np


def _mu(limit):
    mu = np.zeros(limit + 1, dtype=np.int64)
    sieve = bytearray(b"\x01") * (isqrt(limit) + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, isqrt(isqrt(limit)) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(isqrt(limit) + 1) if sieve[i]]
    block = 1 << 20
    for low in range(1, limit + 1, block):
        high = min(limit, low + block - 1)
        rem = np.arange(low, high + 1, dtype=np.int64)
        block_mu = np.ones(high - low + 1, dtype=np.int64)
        for p in primes:
            start = (low + p - 1) // p * p
            if start > high:
                continue
            idx = slice(start - low, None, p)
            sub = rem[idx].copy()
            exp = np.ones(len(sub), dtype=np.int64)
            sub //= p
            while True:
                again = sub % p == 0
                if not np.any(again):
                    break
                sub[again] //= p
                exp[again] += 1
            rem[idx] = sub
            block_mu[idx] *= -1
            block_mu[idx] = np.where(exp >= 2, 0, block_mu[idx])
        block_mu[rem > 1] *= -1
        if low == 1:
            block_mu[0] = 1
        mu[low:high + 1] = block_mu
    return mu


def solve(n=10 ** 7):
    mu = _mu(n)
    inv = np.zeros(n + 1, dtype=np.longdouble)
    inv[1:] = 1.0 / np.arange(1, n + 1, dtype=np.longdouble)
    harmonic = np.cumsum(inv)
    harmonic2 = np.cumsum(inv * inv)
    prefix_mu_over_d = np.cumsum(mu.astype(np.longdouble) * inv)
    prefix_mu_over_d2 = np.cumsum(mu.astype(np.longdouble) * inv * inv)

    total = np.longdouble(0)
    left = 1
    while left <= n:
        m = n // left
        right = n // m
        s1 = prefix_mu_over_d[right] - prefix_mu_over_d[left - 1]
        s2 = prefix_mu_over_d2[right] - prefix_mu_over_d2[left - 1]
        if m >= 2:
            c_val = np.dot(inv[1:m], harmonic[m - 1:0:-1])
            # A1(M) = sum_{p<q, p+q<=M} 1/q
            split = (m + 1) // 2
            a1 = (split - 1) - (harmonic[split] - 1)
            if m - 1 > split:
                a1 += m * (harmonic[m - 1] - harmonic[split]) - (m - 1 - split)
            a2 = (c_val - harmonic2[m // 2]) / 2
            q0 = m // 2 + 1
            p_max = (m - 1) // 2
            g_val = np.dot(harmonic[1:p_max + 1], inv[m - 1:m - p_max - 1:-1]) if p_max else np.longdouble(0)
            f1 = ((harmonic[m] ** 2 - harmonic2[m])
                  - (harmonic[q0 - 1] ** 2 - harmonic2[q0 - 1])) / 2 - g_val
            def sh(k):
                return (k + 1) * harmonic[k] - k if k >= 1 else np.longdouble(0)
            f2 = sh(m - 1) - sh(q0 - 2) - sh(m - q0)
            total += s1 * (a1 - f2) + s2 * (a2 + (n + 1) * f1)
        left = right + 1
    return f"{float(total):.4f}"


if __name__ == "__main__":
    print(solve())
