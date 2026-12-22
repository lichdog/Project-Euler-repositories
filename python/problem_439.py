"""Problem 439: Sum_{i,j<=10^11} sigma(i*j) modulo 10^9.
https://projecteuler.net/problem=439
Approach: sigma(ij) = sum_{d|gcd(i,j)} mu(d) d sigma(i/d) sigma(j/d), so the total is sum_d mu(d) d D(N/d)^2 with D the summatory sigma function; prefix values of mu(d)d and D come from a segmented sieve, large arguments from Du Jiao recursion and hyperbola grouping respectively.
"""
from math import isqrt
import numpy as np

MOD = 1_000_000_000


def _prefix_tables(limit):
    """A(x) = sum_{d<=x} mu(d)d and D(x) = sum_{i<=x} sigma(i), mod MOD."""
    a_prefix = np.zeros(limit + 1, dtype=np.int64)
    d_prefix = np.zeros(limit + 1, dtype=np.int64)
    sieve = bytearray(b"\x01") * (isqrt(limit) + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, isqrt(isqrt(limit)) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(isqrt(limit) + 1) if sieve[i]]
    block = 1 << 20
    run_a = 0
    run_d = 0
    for low in range(1, limit + 1, block):
        high = min(limit, low + block - 1)
        rem = np.arange(low, high + 1, dtype=np.int64)
        mu = np.ones(high - low + 1, dtype=np.int64)
        sigma = np.ones(high - low + 1, dtype=np.int64)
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
            sigma[idx] *= (np.power(p, exp + 1, dtype=np.int64) - 1) // (p - 1)
            mu[idx] *= -1
            mu[idx] = np.where(exp >= 2, 0, mu[idx])
        leftover = rem > 1
        sigma[leftover] *= rem[leftover] + 1
        mu[leftover] *= -1
        if low == 1:
            sigma[0] = 1
            mu[0] = 1
        a_block = np.cumsum(mu * np.arange(low, high + 1, dtype=np.int64)) + run_a
        d_block = np.cumsum(sigma) + run_d
        a_prefix[low:high + 1] = a_block % MOD
        d_prefix[low:high + 1] = d_block % MOD
        run_a = int(a_block[-1])
        run_d = int(d_block[-1])
    return a_prefix, d_prefix


def _tri_mod(values):
    r = values % (2 * MOD)
    return (r * (r + 1) // 2) % MOD


def _d_large(q):
    s = isqrt(q)
    k = np.arange(1, s + 1, dtype=np.int64)
    r = q // k
    term = int(np.sum((k * (r % MOD) % MOD + _tri_mod(r)) % MOD) % MOD)
    tri_s = s * (s + 1) // 2 % MOD
    return (term - s * tri_s) % MOD


def solve(n=10 ** 11):
    limit = min(30_000_000, n)
    a_prefix, d_prefix = _prefix_tables(limit)
    large_count = n // limit if limit < n else 0
    a_large = np.zeros(large_count + 2, dtype=np.int64)
    d_large = np.zeros(large_count + 2, dtype=np.int64)
    for i in range(1, large_count + 1):
        d_large[i] = _d_large(n // i)
    for i in range(large_count, 0, -1):
        v = n // i
        s = isqrt(v)
        # sum_{k=2}^s k A(v/k)
        k = np.arange(2, s + 1, dtype=np.int64)
        q = v // k
        a_q = np.empty(len(k), dtype=np.int64)
        small = q <= limit
        a_q[small] = a_prefix[q[small]]
        if np.any(~small):
            a_q[~small] = a_large[i * k[~small]]
        term1 = int(np.sum((k % MOD) * a_q % MOD) % MOD)
        # sum over q = 1..s-1 of A(q) * (sum of k in interval)
        q2 = np.arange(1, s, dtype=np.int64)
        r = v // q2
        left = np.maximum(s + 1, v // (q2 + 1) + 1)
        s_k = (_tri_mod(r) - _tri_mod(left - 1)) % MOD
        term2 = int(np.sum(s_k * a_prefix[q2] % MOD) % MOD)
        a_large[i] = (1 - term1 - term2) % MOD
    total = 0
    left = 1
    a_left_minus_1 = 0
    while left <= n:
        q = n // left
        right = n // q
        a_right = int(a_prefix[right]) if right <= limit else int(a_large[q])
        diff = (a_right - a_left_minus_1) % MOD
        a_left_minus_1 = a_right
        d_val = int(d_prefix[q]) if q <= limit else int(d_large[left])
        total = (total + diff * d_val % MOD * d_val) % MOD
        left = right + 1
    return total


if __name__ == "__main__":
    print(solve())
