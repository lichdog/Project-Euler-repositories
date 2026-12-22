"""Problem 451: Sum of the largest proper self-inverse residues modulo n, for n up to twenty million.
https://projecteuler.net/problem=451
Approach: Roots of x^2=1 modulo n are determined by sign choices on the prime-power components, apart from the extra roots obtained by adding n/2 when 8 divides n.  A sign choice is encoded by a unitary divisor d of n (coprime to n/d); writing n=dm, the corresponding pair of roots has larger element max(km-1,(d-k)m+1), where km is congruent to 2 modulo d.  Only the smaller of d and m need be tried, so d runs to sqrt(N) and all m are processed together with NumPy.  Tracking also the smallest such larger element gives, for 8|n, the largest sign root below n/2 and hence the best extra root.
Answer: {ans}
"""
import math
import numpy as np

def solve(limit=20000000):
    best = np.ones(limit + 1, dtype=np.int32)
    smallest = np.full(limit + 1, limit + 1, dtype=np.int32)
    root = math.isqrt(limit)
    phi = list(range(root + 1))
    for p in range(2, root + 1):
        if phi[p] == p:
            for j in range(p, root + 1, p):
                phi[j] -= phi[j] // p
    for d in range(3, root + 1):
        m_max = limit // d
        if m_max < 3:
            continue
        # Inverses of residues modulo d, by Euler's theorem, vectorised.
        residues = np.arange(d, dtype=np.int64)
        inv = np.ones(d, dtype=np.int64)
        base = residues.copy()
        exp = phi[d] - 1
        while exp:
            if exp & 1:
                inv = inv * base % d
            base = base * base % d
            exp >>= 1
        k = (2 * inv) % d
        coprime = np.gcd(residues, d) == 1
        coeff = np.where(coprime, np.maximum(k, d - k), 0).astype(np.int32)
        offset = np.where(coprime, np.where(k > d / 2, -1, 1), 0).astype(np.int32)
        m = np.arange(3, m_max + 1, dtype=np.int32)
        m_residues = np.resize((np.arange(d, dtype=np.int32) + 3) % d, len(m))
        candidate = coeff[m_residues] * m + offset[m_residues]
        target = best[3 * d::d]
        np.maximum(target, candidate, out=target)
        # The smallest candidate is only needed when 8 | dm.
        step = 8 // math.gcd(d, 8)
        m0 = ((3 + step - 1) // step) * step
        if m0 <= m_max:
            sub = candidate[m0 - 3::step].copy()
            m_sub = np.arange(m0, m_max + 1, step, dtype=np.int64)
            sub[np.gcd(m_sub, d) != 1] = limit + 1
            target_small = smallest[d * m0::d * step]
            np.minimum(target_small, sub, out=target_small)
    n = np.arange(limit + 1, dtype=np.int64)
    mask = n % 8 == 0
    sign_best = best[mask].astype(np.int64)
    nn = n[mask]
    mm = smallest[mask].astype(np.int64)
    extra = np.where(mm <= limit, 3 * nn // 2 - mm, nn // 2 + 1)
    best[mask] = np.maximum(sign_best, extra).astype(np.int32)
    return int(best[3:].sum(dtype=np.int64))

if __name__ == "__main__":
    print(solve())
