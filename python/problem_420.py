"""Problem 420: 2x2 positive integer matrices that are squares in two ways.
https://projecteuler.net/problem=420
Approach: The two square roots have traces s and Delta with
Delta^2 = s^2 - 4 det, and writing g=gcd(s,Delta), s=g s', Delta=g Delta'
reduces counting to coprime pairs (s',Delta') with s'>Delta' and
g^2(s'^2+Delta'^2) < 2N, weighted by divisor counts coming from the
off-diagonal entries.  The pairs are enumerated with NumPy for each g.
"""
from math import isqrt
import numpy as np

def _divisor_counts(limit):
    rem = np.arange(limit + 1, dtype=np.int32)
    dcount = np.ones(limit + 1, dtype=np.int32)
    dcount[0] = 0
    sieve = np.ones(isqrt(limit) + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, isqrt(isqrt(limit)) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    for p in np.flatnonzero(sieve):
        p = int(p)
        sl = slice(p, None, p)
        r = rem[sl].copy()
        e = np.zeros(r.shape, dtype=np.int32)
        while True:
            mask = (r % p == 0)
            if not mask.any():
                break
            r[mask] //= p
            e[mask] += 1
        rem[sl] = r
        dcount[sl] *= (e + 1)
    dcount[rem > 1] *= 2
    return dcount

def F(N):
    g_max = isqrt((2 * N - 1) // 5)
    dcount = _divisor_counts(g_max * g_max // 4 + 1)
    total = 0
    for g in range(2, g_max + 1):
        # Weights for e = |a-d|/Delta' values: e = g-2u, u=1..g//2,
        # weight = (1 if e=0 else 2) * d(u*(g-u)).
        pref = np.zeros(g, dtype=np.int64)  # pref[e] for e=0..g-1, cumulative
        for u in range(1, g // 2 + 1):
            e = g - 2 * u
            weight = int(dcount[u * (g - u)]) * (1 if e == 0 else 2)
            pref[e] += weight
        pref = np.cumsum(pref)
        R = isqrt((2 * N - 1) // (g * g))
        if g % 2 == 1:
            vals = np.arange(1, R + 1, 2, dtype=np.int64)
        else:
            vals = np.arange(1, R + 1, dtype=np.int64)
        S = np.repeat(vals, vals.size)
        D = np.tile(vals, vals.size)
        mask = (D < S) & (g * g * (S * S + D * D) < 2 * N)
        S, D = S[mask], D[mask]
        if S.size == 0:
            continue
        keep = np.gcd(S, D) == 1
        S, D = S[keep], D[keep]
        if S.size == 0:
            continue
        e_max = (g * D - 1) // S
        e_max = np.minimum(e_max, g - 1)
        total += int(pref[e_max].sum(dtype=np.int64))
    return total

def solve():
    return F(10 ** 7)

if __name__ == "__main__":
    print(solve())
