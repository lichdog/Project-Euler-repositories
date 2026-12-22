"""Problem 448: Sum of average least common multiples up to 99999999019, modulo 999999017.
https://projecteuler.net/problem=448
Approach: The average for n is sum_{e|n} f(e) with f(1)=1 and f(e)=e phi(e)/2, so the total is sum_e f(e) floor(N/e); prefix sums of f at large arguments are expressed through the weighted Mertens function sum mu(d)d, itself obtained by Du Jiao recursion, with segmented-sieve prefixes below 3*10^7.
"""
from math import isqrt
import numpy as np

MOD = 999_999_017
INV2 = pow(2, -1, MOD)
INV6 = pow(6, -1, MOD)


def _prefix_tables(limit):
    a_prefix = np.zeros(limit + 1, dtype=np.int64)
    g_prefix = np.zeros(limit + 1, dtype=np.int64)
    sieve = bytearray(b"\x01") * (isqrt(limit) + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, isqrt(isqrt(limit)) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(isqrt(limit) + 1) if sieve[i]]
    block = 1 << 20
    run_a = 0
    run_g = 0
    for low in range(1, limit + 1, block):
        high = min(limit, low + block - 1)
        values = np.arange(low, high + 1, dtype=np.int64)
        rem = values.copy()
        mu = np.ones(high - low + 1, dtype=np.int64)
        phi = values.copy()
        for p in primes:
            start = (low + p - 1) // p * p
            if start > high:
                continue
            idx = slice(start - low, None, p)
            phi[idx] -= phi[idx] // p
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
            mu[idx] *= -1
            mu[idx] = np.where(exp >= 2, 0, mu[idx])
        leftover = rem > 1
        mu[leftover] *= -1
        phi[leftover] -= phi[leftover] // rem[leftover]
        if low == 1:
            mu[0] = 1
            phi[0] = 1
        f_vals = values * phi // 2
        if low == 1:
            f_vals[0] = 1
        a_block = np.cumsum(mu * values) + run_a
        g_block = np.cumsum(f_vals) + run_g
        a_prefix[low:high + 1] = a_block % MOD
        g_prefix[low:high + 1] = g_block % MOD
        run_a = int(a_block[-1])
        run_g = int(g_block[-1])
    return a_prefix, g_prefix


def _tri_mod(values):
    r = values % (2 * MOD)
    return (r * (r + 1) // 2) % MOD


def _s2_mod(values):
    v = values % MOD
    return v * ((values + 1) % MOD) % MOD * ((2 * values + 1) % MOD) % MOD * INV6 % MOD


def solve(n=99_999_999_019):
    limit = min(30_000_000, n)
    a_prefix, g_prefix = _prefix_tables(limit)
    large_count = n // limit if limit < n else 0
    a_large = np.zeros(large_count + 2, dtype=np.int64)
    # Weighted Mertens A(N/i) by Du Jiao recursion sum_k k A(x/k) = 1.
    for i in range(large_count, 0, -1):
        v = n // i
        s = isqrt(v)
        k = np.arange(2, s + 1, dtype=np.int64)
        q = v // k
        a_q = np.empty(len(k), dtype=np.int64)
        small = q <= limit
        a_q[small] = a_prefix[q[small]]
        if np.any(~small):
            a_q[~small] = a_large[i * k[~small]]
        term1 = int(np.sum((k % MOD) * a_q % MOD) % MOD)
        q2 = np.arange(1, s, dtype=np.int64)
        r = v // q2
        left = np.maximum(s + 1, v // (q2 + 1) + 1)
        s_k = (_tri_mod(r) - _tri_mod(left - 1)) % MOD
        term2 = int(np.sum(s_k * a_prefix[q2] % MOD) % MOD)
        a_large[i] = (1 - term1 - term2) % MOD

    def a_values(values):
        result = np.empty(len(values), dtype=np.int64)
        small = values <= limit
        result[small] = a_prefix[values[small]]
        if np.any(~small):
            result[~small] = a_large[n // values[~small]]
        return result

    # G(N/i) = 1/2 + (1/2) sum_d mu(d) d S2(floor(x/d)).
    g_large = np.zeros(large_count + 2, dtype=np.int64)
    for i in range(1, large_count + 1):
        v = n // i
        s = isqrt(v)
        d_small = np.arange(1, s + 1, dtype=np.int64)
        a_diff_small = (a_prefix[d_small] - a_prefix[d_small - 1]) % MOD
        term_small = int(np.sum(a_diff_small * _s2_mod(v // d_small) % MOD) % MOD)
        q2 = np.arange(1, s, dtype=np.int64)
        r = v // q2
        left = np.maximum(s + 1, v // (q2 + 1) + 1)
        a_diff = (a_values(r) - a_values(left - 1)) % MOD
        term_large = int(np.sum(a_diff * _s2_mod(q2) % MOD) % MOD)
        g_large[i] = (INV2 + INV2 * ((term_small + term_large) % MOD)) % MOD

    total = 0
    left = 1
    g_left_minus_1 = 0
    while left <= n:
        q = n // left
        right = n // q
        g_right = int(g_prefix[right]) if right <= limit else int(g_large[q])
        diff = (g_right - g_left_minus_1) % MOD
        g_left_minus_1 = g_right
        total = (total + diff * (q % MOD)) % MOD
        left = right + 1
    return total


if __name__ == "__main__":
    print(solve())
