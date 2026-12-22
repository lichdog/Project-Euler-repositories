"""Problem 482: Sum of perimeter plus incenter-to-vertex distances over integer triangles where those distances are also integral.
https://projecteuler.net/problem=482
Approach: With tangent lengths x<=y<=z and inradius r, all of x,y,z,r are integers, (x,r), (y,r), (z,r) are Pythagorean legs, and r^2(x+y+z)=xyz; generate triples by Euclid's formula, group tangent lengths by r, and test pairs in NumPy buckets.
"""
import numpy as np
from math import isqrt, sqrt


def S(P):
    smax = P // 2
    rmax = int(smax / sqrt(27))
    while 27 * (rmax + 1) ** 2 <= smax * smax:
        rmax += 1
    while 27 * rmax * rmax > smax * smax:
        rmax -= 1
    tmax = smax // 2
    hmax = isqrt(rmax * rmax + tmax * tmax)
    mmax = isqrt(hmax)
    mm, nn = np.meshgrid(
        np.arange(2, mmax + 1), np.arange(1, mmax), indexing="ij"
    )
    mask = (nn < mm) & (((mm - nn) & 1) == 1) & (np.gcd(mm, nn) == 1)
    m = mm[mask].astype(np.int64)
    n = nn[mask].astype(np.int64)
    a = m * m - n * n
    b = 2 * m * n
    h = m * m + n * n
    keep = h <= hmax
    a, b, h = a[keep], b[keep], h[keep]

    r_parts, x_parts, h_parts = [], [], []
    for leg_r, leg_x in ((a, b), (b, a)):
        scales = np.minimum(rmax // leg_r, tmax // leg_x)
        keep = scales > 0
        leg_r, leg_x, hh, scales = leg_r[keep], leg_x[keep], h[keep], scales[keep]
        total = int(scales.sum())
        idx = np.repeat(np.arange(len(scales)), scales)
        starts = np.cumsum(scales) - scales
        k = np.arange(total, dtype=np.int64) - np.repeat(starts, scales) + 1
        r_parts.append(leg_r[idx] * k)
        x_parts.append(leg_x[idx] * k)
        h_parts.append(hh[idx] * k)
    r = np.concatenate(r_parts)
    x = np.concatenate(x_parts)
    hyp = np.concatenate(h_parts)
    order = np.lexsort((x, r))
    r, x, hyp = r[order], x[order], hyp[order]
    uniq, starts, counts = np.unique(r, return_index=True, return_counts=True)

    total = 0
    for length in np.unique(counts):
        sel = np.flatnonzero(counts == length)
        idx = starts[sel][:, None] + np.arange(length)[None, :]
        xmat = x[idx]
        hmat = hyp[idx]
        ii, jj = np.triu_indices(length)
        X, Y = xmat[:, ii], xmat[:, jj]
        HX, HY = hmat[:, ii], hmat[:, jj]
        r2 = (uniq[sel].astype(np.int64) ** 2)[:, None]
        xy = X * Y
        mask = (xy > r2) & (xy <= 3 * r2)
        if not np.any(mask):
            continue
        Xf, Yf = X[mask], Y[mask]
        HXf, HYf = HX[mask], HY[mask]
        r2f = np.broadcast_to(r2, X.shape)[mask]
        denom = xy[mask] - r2f
        numer = r2f * (Xf + Yf)
        divisible = numer % denom == 0
        if not np.any(divisible):
            continue
        Xf, Yf = Xf[divisible], Yf[divisible]
        HXf, HYf = HXf[divisible], HYf[divisible]
        r2f = r2f[divisible]
        z = numer[divisible] // denom[divisible]
        keep = (z >= Yf) & (Xf + Yf + z <= smax)
        if not np.any(keep):
            continue
        Xf, Yf, z = Xf[keep], Yf[keep], z[keep]
        HXf, HYf, r2f = HXf[keep], HYf[keep], r2f[keep]
        s = z * z + r2f
        hz = np.sqrt(s.astype(np.float64)).astype(np.int64)
        for _ in range(3):
            too_low = (hz + 1) * (hz + 1) <= s
            if np.any(too_low):
                hz[too_low] += 1
            too_high = hz * hz > s
            if np.any(too_high):
                hz[too_high] -= 1
        good = hz * hz == s
        total += int(
            np.sum(
                2 * (Xf[good] + Yf[good] + z[good])
                + HXf[good]
                + HYf[good]
                + hz[good]
            )
        )
    return total


def solve():
    return S(10**7)


if __name__ == "__main__":
    print(solve())
