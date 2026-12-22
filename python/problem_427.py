"""Problem 427: Sum of longest constant run lengths over all n-sequences for n = 7500000, modulo 1000000009.
https://projecteuler.net/problem=427
Approach: Expanding the generating function for sequences avoiding a run of length k and summing over k gives a double sum over pairs (k, j) with kj <= n involving binomial terms; factorials and powers are precomputed by blocked prefix products and the pair sum is vectorised, splitting at sqrt(n).
"""
from math import isqrt
import numpy as np

MOD = 1_000_000_009


def _prefix_product(values):
    """Prefix products modulo MOD by blocked doubling scans."""
    n = len(values)
    if n <= 16:
        out = np.empty(n, dtype=np.int64)
        acc = 1
        for i, v in enumerate(values):
            acc = acc * int(v) % MOD
            out[i] = acc
        return out
    block = 16
    padded = np.ones(((n + block - 1) // block) * block, dtype=np.int64)
    padded[:n] = values
    a = padded.reshape(-1, block)
    offset = 1
    while offset < block:
        a[:, offset:] = a[:, offset:] * a[:, :-offset] % MOD
        offset *= 2
    block_totals = a[:, -1].copy()
    block_prefix = _prefix_product(block_totals)
    exclusive = np.empty_like(block_prefix)
    exclusive[0] = 1
    exclusive[1:] = block_prefix[:-1]
    a = a * exclusive[:, None] % MOD
    return a.reshape(-1)[:n]


def _pow_array(base, n):
    result = np.empty(n + 1, dtype=np.int64)
    block = 65536
    offsets = np.empty(block, dtype=np.int64)
    offsets[0] = 1
    for i in range(1, block):
        offsets[i] = offsets[i - 1] * base % MOD
    for start in range(0, n + 1, block):
        end = min(n + 1, start + block)
        result[start:end] = pow(base, start, MOD) * offsets[:end - start] % MOD
    return result


def solve(n=7_500_000):
    fact = np.empty(n + 1, dtype=np.int64)
    fact[0] = 1
    if n:
        fact[1:] = _prefix_product(np.arange(1, n + 1, dtype=np.int64))
    invfact = np.empty(n + 1, dtype=np.int64)
    invfact_n = pow(int(fact[n]), MOD - 2, MOD)
    if n:
        rev_prefix = _prefix_product(np.arange(n, 0, -1, dtype=np.int64))
        suffix = np.empty(n + 2, dtype=np.int64)
        suffix[n + 1] = 1
        suffix[1:n + 1] = rev_prefix[::-1]
        invfact[:] = invfact_n * suffix[1:n + 2] % MOD
    else:
        invfact[0] = 1
    pow_n = _pow_array(n % MOD, n)
    pow_neg = _pow_array((-(n - 1)) % MOD, n)
    w = invfact * pow_n % MOD

    pair_sum = 0
    split = isqrt(n)
    chunk = 1_000_000
    # Pairs with j <= sqrt(n), grouped by j.
    for j in range(1, split + 1):
        k_max = n // j
        diff_total = 0
        for start in range(1, k_max + 1, chunk):
            k = np.arange(start, min(k_max, start + chunk - 1) + 1, dtype=np.int64)
            t = k * j
            u1 = fact[n - t + j] * w[n - t] % MOD
            diff_total += int(np.sum(u1, dtype=np.int64))
            k2_max = min(k[-1], n // (j + 1))
            if k2_max >= start:
                k2 = k[:k2_max - start + 1]
                t2 = k2 * (j + 1)
                u2 = fact[n - t2 + j] * w[n - t2] % MOD
                diff_total -= int(np.sum(u2, dtype=np.int64))
        pair_sum = (pair_sum + int(pow_neg[j]) * int(invfact[j]) % MOD * (diff_total % MOD)) % MOD
    # Pairs with j > sqrt(n) (so k <= sqrt(n)), grouped by k.
    for k in range(1, split + 1):
        j_max = n // k
        if j_max <= split:
            continue
        for start in range(split + 1, j_max + 1, chunk):
            j = np.arange(start, min(j_max, start + chunk - 1) + 1, dtype=np.int64)
            t = k * j
            u1 = fact[n - t + j] * w[n - t] % MOD * invfact[j] % MOD
            diff = u1
            valid = t + k <= n
            if np.any(valid):
                jv = j[valid]
                t2 = t[valid] + k
                u2 = fact[n - t2 + jv] * w[n - t2] % MOD * invfact[jv] % MOD
                diff[valid] -= u2
            pair_sum = (pair_sum + int(np.sum(pow_neg[j] * (diff % MOD) % MOD, dtype=np.int64))) % MOD
    total = (pow(n, n, MOD) - 1) * pow(n - 1, MOD - 2, MOD) % MOD if n > 1 else 0
    return (total - pair_sum) % MOD


if __name__ == "__main__":
    print(solve())
