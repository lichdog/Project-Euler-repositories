"""Problem 404: Counting canonical ellipsoidal triplets with a <= 10^17.
https://projecteuler.net/problem=404
Approach: The intersection distances satisfy 1/b^2+1/c^2=5/(4a^2) with
a<b<sqrt(8/5)a<c<2a.  Rational points (2a/b,2a/c) on x^2+y^2=5 are
parametrised by coprime (p,r) via lines through (1,2), giving primitive
triplets; the answer sums floor(N/a) over primitive a.  The reduction
factor when passing to the primitive triplet is 2*d^2 where d is 1,2,5
or 10 according to parity and r mod 5, which bounds p and, for large p,
restricts r to a single residue class modulo 10.
"""
import os
from multiprocessing import Pool
import numpy as np

def _count_p_range(args):
    p_lo, p_hi, n = args
    total = 0
    # a_prim > 2.308 p^4 / d^2, so d must exceed sqrt(2.308 p^4 / n).
    for p in range(p_lo, p_hi + 1):
        d_min = (2.308 * p ** 4 / n) ** 0.5
        # r/p must lie in ((sqrt(40)-2)/6, 1).
        r_min = int(p * 0.7207)
        while 3 * r_min * r_min + 2 * p * r_min - 3 * p * p <= 0:
            r_min += 1
        while r_min > 1 and 3 * (r_min - 1) ** 2 + 2 * p * (r_min - 1) - 3 * p * p > 0:
            r_min -= 1
        if r_min >= p:
            continue
        if d_min > 5:
            # Need d = 10: p odd, r odd and r = 3p (mod 5).
            if p % 2 == 0:
                continue
            residue = next(x for x in range(10)
                           if x % 2 == 1 and x % 5 == (3 * p) % 5)
            start = r_min + (residue - r_min) % 10
            r = np.arange(start, p, 10, dtype=np.int64)
            if r.size == 0:
                continue
            r = r[np.gcd(p, r) == 1]
            if r.size == 0:
                continue
            d = np.full(r.shape, 10, dtype=np.int64)
        else:
            r = np.arange(r_min, p, dtype=np.int64)
            # d = (2 if p,r both odd) * (5 if r = 3p mod 5).
            d = np.ones(r.shape, dtype=np.int64)
            if p % 2 == 1:
                d = np.where(r % 2 == 1, d * 2, d)
            d = np.where(r % 5 == (3 * p) % 5, d * 5, d)
            if d_min > 1:
                keep = d >= d_min
                r, d = r[keep], d[keep]
                if r.size == 0:
                    continue
            keep = np.gcd(p, r) == 1
            r, d = r[keep], d[keep]
            if r.size == 0:
                continue
        xn = -p * p + 4 * p * r + r * r
        yn = 2 * (p * p + p * r - r * r)
        # xn and yn are both divisible by d; dividing first avoids
        # int64 overflow in the product.
        a_prim = (xn // d) * (yn // d) // 2
        a_prim = a_prim[a_prim <= n]
        if a_prim.size:
            total += int(np.sum(n // a_prim, dtype=np.int64))
    return total

def solve(n=10 ** 17):
    # a_prim > 0.023 * p^4, so p is bounded as follows.
    p_max = int((n / 0.023) ** 0.25) + 2
    workers = min(4, os.cpu_count() or 1)
    if workers == 1 or p_max < 2000:
        return _count_p_range((2, p_max, n))
    chunks = []
    step = max(1, p_max // (workers * 20))
    starts = list(range(2, p_max + 1, step))
    for s in reversed(starts):
        chunks.append((s, min(p_max, s + step - 1), n))
    with Pool(workers) as pool:
        return sum(pool.map(_count_p_range, chunks))

if __name__ == "__main__":
    print(solve())
