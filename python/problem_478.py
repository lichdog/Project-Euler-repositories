"""Problem 478: Number of subsets of primitive triples whose average direction is (1,1,1), modulo 11^8.
https://projecteuler.net/problem=478
Approach: Failing subsets are those lying in an open half-plane through the centroid; an angular sweep reduces the count to lines through the centroid, whose ray populations are evaluated for all directions at once with totient/Mobius sieves and NumPy.
"""
import numpy as np
from math import isqrt

MOD = 11**8


def phi_mu(n):
    phi = np.arange(n + 1, dtype=np.int64)
    mu = np.ones(n + 1, dtype=np.int8)
    rem = np.arange(n + 1, dtype=np.int64)
    small = bytearray(b"\x01") * (isqrt(n) + 1)
    small[0:2] = b"\x00\x00"
    for i in range(2, isqrt(isqrt(n)) + 1):
        if small[i]:
            small[i * i :: i] = b"\x00" * ((isqrt(n) - i * i) // i + 1)
    for p in range(2, isqrt(n) + 1):
        if not small[p]:
            continue
        phi[p::p] -= phi[p::p] // p
        mu[p::p] *= -1
        if p * p <= n:
            mu[p * p :: p * p] = 0
        power = p
        while power <= n:
            rem[power::power] //= p
            if power > n // p:
                break
            power *= p
    # Any remaining factor > 1 is a single prime larger than sqrt(n).
    idx = rem > 1
    phi[idx] -= phi[idx] // rem[idx]
    mu[idx] *= -1
    phi[0] = 0
    mu[0] = 0
    if n >= 1:
        phi[1] = 1
        mu[1] = 1
    return phi, mu


def E(n):
    phi, mu = phi_mu(n)
    phi_sum = int(phi.sum())
    B = np.cumsum(phi)
    mu_prefix = np.cumsum(mu.astype(np.int64))
    # M = number of primitive triples in [0,n]^3, by Mobius inversion
    # grouped over intervals where n//d is constant.
    M = 0
    d = 1
    while d <= n:
        q = n // d
        d_max = n // q
        mu_sum = int(mu_prefix[d_max] - mu_prefix[d - 1])
        M += mu_sum * ((q + 1) ** 3 - 1)
        d = d_max + 1
    del mu_prefix
    # T(m) = #{1<=s<=n : gcd(s,m)=1} = sum_{d|m} mu(d) * (n//d).
    T = np.zeros(n + 1, dtype=np.int64)
    d0 = min(50000, n)
    for d in range(1, d0 + 1):
        if mu[d]:
            T[d::d] += int(mu[d]) * (n // d)
    if d0 < n:
        floor_nd = n // np.arange(d0 + 1, n + 1, dtype=np.int64)
        for k in range(1, n // (d0 + 1) + 1):
            d_end = n // k
            if d_end <= d0:
                continue
            T[k * (d0 + 1) : k * d_end + 1 : k] += (
                mu[d0 + 1 : d_end + 1].astype(np.int64)
                * floor_nd[: d_end - d0]
            )
        del floor_nd
    A = np.cumsum(T)
    del T
    H = np.arange(1, n + 1, dtype=np.int64)
    K = n // H
    R = A[K] - H * B[K] + 1
    del A, B, K, H
    # S = sum_H phi(H) * 2^(-R(H)) modulo MOD, by 11-bit exponent chunks.
    inv2 = (MOD + 1) // 2
    pow_arr = np.ones(n, dtype=np.int64)
    chunks = (int(R.max()).bit_length() + 10) // 11 if n else 0
    for c in range(chunks):
        base = pow(inv2, 1 << (11 * c), MOD)
        table = np.empty(2048, dtype=np.int64)
        table[0] = 1
        for i in range(1, 2048):
            table[i] = table[i - 1] * base % MOD
        pow_arr = pow_arr * table[(R >> (11 * c)) & 2047] % MOD
    del R
    phi64 = phi[1:]
    low = pow_arr & 32767
    high = pow_arr >> 15
    S = (int(np.sum(phi64 * low)) + 32768 * int(np.sum(phi64 * high))) % MOD
    half = pow(2, (M + 1) // 2, MOD)
    return (pow(2, M, MOD) - 1 - 3 * phi_sum * half + 3 * half * S) % MOD


def solve():
    return E(10**7)


if __name__ == "__main__":
    print(solve())
