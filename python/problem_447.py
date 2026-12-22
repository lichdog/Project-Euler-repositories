"""Problem 447: Sum of retraction counts R(n) for n up to 10^14, modulo 1000000007.
https://projecteuler.net/problem=447
Approach: R(n) = h(n) - n where h(n) = prod_{p^e||n} (1 + p^e); the Dirichlet series of h gives sum_{n<=N} h(n) = sum_t mu(t) t D(N/t^2) with D the summatory sigma function, evaluated by a segmented sieve plus hyperbola grouping for large arguments.
"""
from math import isqrt
import numpy as np

MOD = 1_000_000_007
INV2 = (MOD + 1) // 2


def _small_primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(limit + 1) if sieve[i]]


def _mu_and_sigma_prefix(limit):
    mu = np.zeros(limit + 1, dtype=np.int64)
    sigma = np.zeros(limit + 1, dtype=np.int64)
    primes = _small_primes(isqrt(limit) + 1)
    block = 1 << 20
    for low in range(1, limit + 1, block):
        high = min(limit, low + block - 1)
        rem = np.arange(low, high + 1, dtype=np.int64)
        block_mu = np.ones(high - low + 1, dtype=np.int64)
        block_sigma = np.ones(high - low + 1, dtype=np.int64)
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
            block_sigma[idx] *= (np.power(p, exp + 1, dtype=np.int64) - 1) // (p - 1)
            block_mu[idx] *= -1
            block_mu[idx] = np.where(exp >= 2, 0, block_mu[idx])
        leftover = rem > 1
        block_sigma[leftover] *= rem[leftover] + 1
        block_mu[leftover] *= -1
        if low == 1:
            block_sigma[0] = 1
            block_mu[0] = 1
        mu[low:high + 1] = block_mu
        sigma[low:high + 1] = block_sigma
    return mu, np.cumsum(sigma)


def _sigma_summatory_large(x, arange_cache):
    """D(x) = sum_{i<=x} sigma(i) modulo MOD, by hyperbola grouping."""
    s = isqrt(x)
    i = arange_cache[:s]
    q = x // i
    q_mod = q % MOD
    term1 = int(np.sum((i * q_mod) % MOD) % MOD)
    tri = q_mod * ((q_mod + 1) % MOD) % MOD * INV2 % MOD
    bound = np.empty_like(q)
    bound[:-1] = np.maximum(s, q[1:])
    bound[-1] = max(s, x // (s + 1))
    bound_mod = bound % MOD
    tri_bound = bound_mod * ((bound_mod + 1) % MOD) % MOD * INV2 % MOD
    diff = (tri - tri_bound) % MOD
    term2 = int(np.sum((i * diff) % MOD) % MOD)
    return (term1 + term2) % MOD


def solve(n=10 ** 14):
    root = isqrt(n)
    limit = min(root, 10_000_000)
    mu, sigma_prefix = _mu_and_sigma_prefix(limit)
    arange_cache = np.arange(1, root + 1, dtype=np.int64)
    total = 0
    # t with N/t^2 above the sieved range: hyperbola grouping.
    t_split = isqrt(n // limit) if limit else root
    for t in range(1, min(root, t_split) + 1):
        if mu[t]:
            d_val = _sigma_summatory_large(n // (t * t), arange_cache)
            total = (total + int(mu[t]) * t * d_val) % MOD
    # Remaining t: D(N/t^2) from the sigma prefix table.
    if root > t_split:
        ts = np.arange(t_split + 1, root + 1, dtype=np.int64)
        xs = n // (ts * ts)
        d_vals = sigma_prefix[xs] % MOD
        coeff = (mu[ts] * ts) % MOD
        chunk = 1_000_000
        for start in range(0, len(ts), chunk):
            part = (coeff[start:start + chunk] * d_vals[start:start + chunk]) % MOD
            total = (total + int(np.sum(part))) % MOD
    subtract = (n % MOD) * ((n + 1) % MOD) % MOD * INV2 % MOD
    return (total - subtract) % MOD


if __name__ == "__main__":
    print(solve())
