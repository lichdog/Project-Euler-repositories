"""Problem 484: Sum of gcd(k, k') for k up to 5*10^15, where k' is the arithmetic derivative.
https://projecteuler.net/problem=484
Approach: Writing the summand as a Dirichlet convolution with 1 leaves a sum over powerful integers, enumerated as u^2*v^3 with v odd and squarefree and evaluated in NumPy chunks.
"""
import math
from collections import defaultdict

import numpy as np

SMALL_ADJ = [3, 5, 7, 11, 13]


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def adj_factor(p, alpha, beta):
    f = 2 * alpha + 3 * beta
    if f == 0:
        return 1
    if f % p == 1:
        return 0
    if f % p == 0:
        return 1 + p
    return 1


def summatory(N):
    umax = math.isqrt(N)
    vmax = int(round(N ** (1 / 3))) + 2
    while vmax**3 > N:
        vmax -= 1
    while (vmax + 1) ** 3 <= N:
        vmax += 1

    spf = list(range(vmax + 1))
    for i in range(2, int(vmax**0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, vmax + 1, i):
                if spf[j] == j:
                    spf[j] = i
    phi = [0] * (vmax + 1)
    phi[1] = 1
    factors = [[] for _ in range(vmax + 1)]
    squarefree = [True] * (vmax + 1)
    for i in range(2, vmax + 1):
        p = spf[i]
        m = i // p
        factors[i] = factors[m] + ([] if p in factors[m] else [p])
        if m % p == 0:
            squarefree[i] = False
            phi[i] = phi[m] * p
        else:
            phi[i] = phi[m] * (p - 1)

    groups = defaultdict(list)
    for v in range(1, vmax + 1, 2):
        if squarefree[v]:
            pattern = tuple(p for p in SMALL_ADJ if v % p == 0)
            groups[pattern].append((v, math.isqrt(N // (v**3))))

    prime_powers = []
    for p in primes_upto(math.isqrt(umax) + 1):
        q = p
        e = 1
        while q <= umax:
            prime_powers.append((q, e, p))
            if q > umax // p:
                break
            q *= p
            e += 1

    total = 0
    chunk = 2_000_000
    for L in range(1, umax + 1, chunk):
        R = min(umax, L + chunk - 1)
        size = R - L + 1
        # A(u) = product over p|u of (p-1)*p^(2*v_p(u)-2), for u in [L,R].
        A = np.ones(size, dtype=np.int64)
        rem = np.arange(L, R + 1, dtype=np.int64)
        for q, e, p in prime_powers:
            if q > R:
                break
            start = ((L + q - 1) // q) * q - L
            if start >= size:
                continue
            if e == 1:
                A[start::q] *= p - 1
            else:
                A[start::q] *= p * p
            rem[start::q] //= p
        mask = rem > 1
        A[mask] *= rem[mask] - 1
        del rem, mask

        u_values = np.arange(L, R + 1, dtype=np.int64)
        for pattern, vs in groups.items():
            if all(U < L for _, U in vs):
                continue
            Aadj = A.copy()
            # Prime 2 adjustment: factor 3 for even u.
            first_even = 0 if L % 2 == 0 else 1
            Aadj[first_even::2] *= 3
            for p in SMALL_ADJ:
                beta = 1 if p in pattern else 0
                factor = np.full(size, adj_factor(p, 0, beta), dtype=np.int64)
                alpha = 1
                q = p
                while q <= R:
                    start = ((L + q - 1) // q) * q - L
                    if start < size:
                        factor[start::q] = adj_factor(p, alpha, beta)
                    if q > R // p:
                        break
                    q *= p
                    alpha += 1
                Aadj *= factor
                del factor
            for v, U in vs:
                if U < L:
                    continue
                end = min(U, R) - L + 1
                g = Aadj[:end] * (v * phi[v])
                for p in factors[v]:
                    start = ((L + p - 1) // p) * p - L
                    if start < end:
                        g[start:end:p] //= p - 1
                        g[start:end:p] *= p * p
                u = u_values[:end]
                term = g * (N // (u * u * (v**3)))
                total += int(np.sum(term & 0xFFFFFFFF, dtype=np.int64))
                total += int(np.sum(term >> 32, dtype=np.int64)) << 32
            del Aadj
    return total - 1  # remove the k=1 term


def solve():
    return summatory(5 * 10**15)


if __name__ == "__main__":
    print(solve())
