"""Problem 251: Count Cardano triplets with sum at most 110 million.
Approach: Cubing gives a=3m-1 and b^2*c=m^2*(8m-3).  Writing d=gcd(m,b),
m=d*m1 and b=d*b1 leads to b1^2*k=8*d*m1-3 with c=m1^2*k; for coprime
b1,m1 the admissible k form one residue class modulo 8*m1, counted in
vectorised blocks using Euler's theorem for the modular inverse.
Answer: 18946051
"""
import numpy as np


def count_triplets(limit):
    m_max = int(limit ** 0.5) + 2
    b_max = int((limit / 0.8) ** 0.5) + 10
    phi_limit = 8 * m_max
    phi = np.arange(phi_limit + 1, dtype=np.int64)
    for p in range(2, phi_limit + 1):
        if phi[p] == p:
            phi[p::p] -= phi[p::p] // p
    bs = np.arange(1, b_max + 1, 2, dtype=np.int64)
    ms = np.arange(1, m_max + 1, dtype=np.int64)
    total = 0
    for start in range(0, len(bs), 256):
        b = bs[start:start + 256][:, None]
        m = ms[None, :]
        denom = b ** 3 + 3 * b * b * m + 8 * m ** 3
        k_max = (8 * m * limit - m - 3 * b) // denom
        mask = (k_max >= 1) & (np.gcd(b, m) == 1)
        bb, mm = np.broadcast_arrays(b, m)
        b1, m1, k_max = bb[mask], mm[mask], k_max[mask]
        if len(b1) == 0:
            continue
        mod = 8 * m1
        exponent = phi[mod] - 1
        inverse = np.ones(len(b1), dtype=np.int64)
        base = (b1 * b1) % mod
        while np.any(exponent):
            inverse = np.where(exponent & 1, (inverse * base) % mod, inverse)
            base = (base * base) % mod
            exponent >>= 1
        k0 = (-3 * inverse) % mod
        k0 = np.where(k0 == 0, mod, k0)
        valid = k0 <= k_max
        total += int(np.sum(1 + (k_max[valid] - k0[valid]) // mod[valid]))
    return total


def solve():
    return count_triplets(110_000_000)


if __name__ == "__main__":
    print(solve())
