"""Problem 440: Triple sum over a, b, c <= 2000 of gcd(T(c^a), T(c^b)) for the tiling counts T, modulo 987898789.
https://projecteuler.net/problem=440
Approach: T(n) is a Lucas sequence U_{n+1}, whose gcd is U at the gcd of the indices; gcd(c^a+1, c^b+1) depends only on gcd(a, b) and parities, reducing the sum to coprime-pair counts times values T(c^g), computed for all c at once with Lucas doubling formulas.
"""
import numpy as np

MOD = 987_898_789
INV2 = (MOD + 1) // 2

def _mobius(limit):
    mu = [1] * (limit + 1)
    primes = []
    is_composite = [False] * (limit + 1)
    for i in range(2, limit + 1):
        if not is_composite[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > limit:
                break
            is_composite[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu

def _pair_counts(limit):
    """A[m] = coprime pairs <= m; B[m] = both-odd coprime pairs <= m."""
    mu = _mobius(limit)
    a_counts = [0] * (limit + 1)
    b_counts = [0] * (limit + 1)
    for m in range(1, limit + 1):
        total_a = total_b = 0
        for d in range(1, m + 1):
            if mu[d] == 0:
                continue
            q = m // d
            total_a += mu[d] * q * q
            if d % 2:
                odd = (q + 1) // 2
                total_b += mu[d] * odd * odd
        a_counts[m] = total_a
        b_counts[m] = total_b
    return a_counts, b_counts

def _double(u, v, parity):
    """Lucas pair (U, V) at index m -> index 2m; parity = m mod 2 array."""
    return u * v % MOD, (v * v - 2 * (1 - 2 * parity)) % MOD

def _add(u1, v1, u2, v2):
    """Lucas pairs at indices m, n -> index m + n."""
    u = (u1 * v2 + u2 * v1) % MOD * INV2 % MOD
    v = (v1 * v2 + 104 * u1 % MOD * u2) % MOD * INV2 % MOD
    return u, v

def _multiply_index(u, v, n_parity, c):
    """Lucas pair at index n (per element) -> index n * c (per element)."""
    ru = np.zeros_like(u)  # result index k * n, starting at k = 0
    rv = np.full_like(v, 2)
    k = np.zeros_like(c)
    max_bit = int(c.max()).bit_length() - 1
    for bit in range(max_bit, -1, -1):
        parity = (k & 1) & n_parity
        ru, rv = _double(ru, rv, parity)
        k = k * 2
        mask = (c >> bit) & 1 == 1
        if np.any(mask):
            ru[mask], rv[mask] = _add(ru[mask], rv[mask], u[mask], v[mask])
            k[mask] += 1
    return ru, rv

def solve(limit=2000):
    a_counts, b_counts = _pair_counts(limit)
    c = np.arange(1, limit + 1, dtype=np.int64)
    # Lucas pair at index n = c^g, starting at g = 0 (n = 1).
    u = np.ones(limit, dtype=np.int64)
    v = np.full(limit, 10, dtype=np.int64)
    n_parity = np.ones(limit, dtype=np.int64)
    total = 0
    else_per_c = sum(10 if ci % 2 else 1 for ci in range(1, limit + 1))
    for g in range(1, limit + 1):
        u, v = _multiply_index(u, v, n_parity, c)
        n_parity = c & 1  # parity of c^g for g >= 1
        m = limit // g
        both = b_counts[m]
        other = a_counts[m] - both
        t_values = (10 * u + v) % MOD * INV2 % MOD  # T(c^g) = U_{c^g + 1}
        total = (total + both * int(np.sum(t_values) % MOD)
                 + other * else_per_c) % MOD
    return total

if __name__ == "__main__":
    print(solve())
