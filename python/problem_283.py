"""Problem 283: Sum the perimeters of integer-sided triangles whose area-to-perimeter ratio is a positive integer at most 1000.
Approach: With inradius r = 2k and tangent lengths x <= y <= z, the condition is xyz = r^2(x+y+z).  Writing xy-r^2 = ra/b in lowest terms makes a a divisor of r(x^2+r^2) and b a divisor of r; divisors are generated for all x at once with NumPy from a smallest-prime-factor table, and the values of r are split over worker processes.
Answer: 28038042525570324
"""
import os
from math import gcd, isqrt
from multiprocessing import Pool
import numpy as np

_SPF = None

def _build_spf(limit):
    spf = np.zeros(limit + 1, dtype=np.int32)
    for i in range(2, isqrt(limit) + 1):
        if spf[i] == 0:
            spf[i] = i
            idx = np.arange(i * i, limit + 1, i)
            mask = spf[idx] == 0
            spf[idx[mask]] = i
    return spf

def _perimeter_sum_r(r):
    xmax = isqrt(3 * r * r)
    x = np.arange(1, xmax + 1, dtype=np.int64)
    s = x * x + r * r
    remaining = s.copy()
    factor_cols = []
    for _ in range(10):
        if np.all(remaining == 1):
            break
        p = _SPF[remaining].astype(np.int64)
        p = np.where((p == 0) & (remaining > 1), remaining, p)
        p = np.where(remaining == 1, 1, p)
        e = np.zeros(xmax, dtype=np.int32)
        mask = (p > 1) & (remaining % p == 0)
        while np.any(mask):
            remaining[mask] //= p[mask]
            e[mask] += 1
            mask = (p > 1) & (remaining % p == 0)
        factor_cols.append((p, e))
    # Merge the prime factors of r into the factorisation of s, giving
    # the factorisation of r*s for every x.
    rr, q = r, 2
    r_factors = []
    while q * q <= rr:
        if rr % q == 0:
            f = 0
            while rr % q == 0:
                rr //= q
                f += 1
            r_factors.append((q, f))
        q += 1 if q == 2 else 2
    if rr > 1:
        r_factors.append((rr, 1))
    for q, f in r_factors:
        found = np.zeros(xmax, bool)
        for pp, ee in factor_cols:
            mask = pp == q
            ee[mask] += f
            found |= mask
        if not np.all(found):
            factor_cols.append((np.where(found, 1, q).astype(np.int64),
                                np.where(found, 0, f).astype(np.int32)))
    # Generate divisors a of r*s, pruning a > r*sqrt(s) (needed for y <= z).
    thresh = (r * np.sqrt(s.astype(np.float64)) + 1).astype(np.int64)
    div_val = np.ones(xmax, dtype=np.int64)
    div_x = np.arange(xmax, dtype=np.int32)
    for p, e in factor_cols:
        reps = e[div_x]
        total = int(reps.sum())
        if total == 0:
            continue
        new_x = np.repeat(div_x, reps)
        starts = np.zeros(len(reps), dtype=np.int64)
        if len(reps) > 1:
            np.cumsum(reps[:-1], out=starts[1:])
        i_vals = np.arange(total, dtype=np.int64) - np.repeat(starts, reps)
        x_starts = np.zeros(xmax, dtype=np.int64)
        if xmax > 1:
            np.cumsum(e[:-1], out=x_starts[1:])
        mult = np.empty(int(e.sum()), dtype=np.int64)
        cur = np.ones(xmax, dtype=np.int64)
        for i in range(1, int(e.max()) + 1):
            cur = cur * p
            mask = e >= i
            mult[x_starts[mask] + i - 1] = cur[mask]
        new_val = np.repeat(div_val, reps) * mult[x_starts[new_x] + i_vals]
        div_val = np.concatenate([div_val, new_val])
        div_x = np.concatenate([div_x, new_x])
        keep = div_val <= thresh[div_x]
        div_val, div_x = div_val[keep], div_x[keep]
    a = div_val.astype(np.int32)
    g0_x = np.gcd(r, x)
    xprime_x = x // g0_x
    rprime_x = r // g0_x
    grx_x = np.gcd(r, xprime_x)
    mod_x = xprime_x // grx_x
    inv_x = np.zeros(xmax, dtype=np.int64)
    for i in range(xmax):
        mm = int(mod_x[i])
        inv_x[i] = pow((r // int(grx_x[i])) % mm, -1, mm) if mm > 1 else 0
    x_entry = x[div_x].astype(np.int32)
    s_entry = s[div_x]
    rprime = rprime_x[div_x].astype(np.int32)
    grx = grx_x[div_x].astype(np.int32)
    mod = mod_x[div_x].astype(np.int32)
    g0 = g0_x[div_x].astype(np.int32)
    mask = a % grx == 0
    a, div_x, x_entry, s_entry, rprime, grx, mod, g0 = (
        a[mask], div_x[mask], x_entry[mask], s_entry[mask],
        rprime[mask], grx[mask], mod[mask], g0[mask])
    inv = inv_x[div_x].astype(np.int32)
    # b must satisfy r*b = -a (mod x/gcd(r, x)); b_res is its residue
    # modulo mod, and b itself must divide r/gcd(r, x).
    b_res = ((-(a // grx) % mod) * inv) % mod
    divisors_r = [d for d in range(1, r + 1) if r % d == 0]
    total = 0
    def process(idx, b):
        nonlocal total
        if len(idx) == 0:
            return
        keep = r % (b * g0[idx]) == 0
        idx, b = idx[keep], b[keep]
        if len(idx) == 0:
            return
        keep = np.gcd(a[idx], b) == 1
        idx, b = idx[keep], b[keep]
        if len(idx) == 0:
            return
        aa = a[idx].astype(np.int64)
        xx = x_entry[idx].astype(np.int64)
        d = r * aa // b
        e = r * s_entry[idx] * b // aa
        keep = ((d + r * r) % xx == 0) & ((e + r * r) % xx == 0)
        xx, d, e = xx[keep], d[keep], e[keep]
        if len(xx) == 0:
            return
        y = (d + r * r) // xx
        z = (e + r * r) // xx
        keep = (y >= xx) & (z >= y)
        total += int((2 * (xx[keep] + y[keep] + z[keep])).sum())
    active = np.arange(len(a))
    t = 0
    while len(active) > 0 and t < 30:
        b = b_res[active] + t * mod[active]
        valid = (b > 0) & (b <= rprime[active])
        process(active[valid], b[valid])
        active = active[b + mod[active] <= rprime[active]]
        t += 1
        if len(active) < 3000:
            break
    if len(active) > 0:
        threshold = b_res[active] + (t - 1) * mod[active]
        for bval in divisors_r:
            mask = ((bval > threshold) & (bval <= rprime[active])
                    & (bval % mod[active] == b_res[active]))
            idx = active[mask]
            process(idx, np.full(len(idx), bval, dtype=np.int32))
    return total

def _sum_chunk(rs):
    return sum(_perimeter_sum_r(r) for r in rs)

def solve():
    global _SPF
    _SPF = _build_spf(16_000_000)
    rs = list(range(2, 2001, 2))
    workers = min(4, os.cpu_count() or 1)
    if workers == 1:
        return _sum_chunk(rs)
    chunks = [[] for _ in range(workers * 10)]
    weights = [0] * len(chunks)
    for r in sorted(rs, reverse=True):
        i = min(range(len(chunks)), key=lambda j: weights[j])
        chunks[i].append(r)
        weights[i] += r
    with Pool(workers) as pool:
        return sum(pool.map(_sum_chunk, chunks))

if __name__ == "__main__":
    print(solve())
