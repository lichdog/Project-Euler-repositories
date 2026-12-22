"""Problem 397: Number of triangles on parabolas y = x^2/k, k <= 10^6,
with integer x-coordinates in [-10^9, 10^9] and a 45-degree angle.
https://projecteuler.net/problem=397
Approach: With x = a+b, z = a+c, y = b+c the three 45-degree
conditions factor as (x-k)(z+k) = (z-k)(y+k) = (x+k)(y-k) = -2k^2.
For a fixed angle the condition fixes a divisor pair s*t = 2k^2 and
leaves one free variable in an interval with a parity condition;
summing the resulting linear formulas over divisor pairs needs
tau(2k^2), sigma(2k^2) (sieved from the factorisation of k) and the
partial divisor sum sum_{t|2k^2, t>k} (t-k), which is evaluated by
swapping the summation over the complementary divisor s < 2k.
Pairs where the interval is truncated by the x-bound have a small
divisor and are corrected by direct enumeration.  Triangles with
two 45-degree angles correspond to coprime divisor pairs of k and
are counted by a parametrisation over coprime (a, b); inclusion-
exclusion over the three angles finishes the count.
"""
import math

import numpy as np


def _primes_upto(n):
    sieve = np.ones(n + 1, bool)
    sieve[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return np.flatnonzero(sieve).tolist()


def _overlaps(k_max, x_max):
    """Counts of triangles with angles A=C=45 and A=B=45 degrees."""
    ac = ab = 0
    a = 1
    while a * (a + 1) // 2 <= k_max:
        b = 1
        while a * b * (a + b) // 2 <= k_max:
            ell = (a + b) // math.gcd(a + b, 2)
            if a * b * ell <= k_max and math.gcd(a, b) == 1:
                count = k_max // (a * b * ell)
                denom = ell * ((a * a + b * b) * (a + b)
                               + a * b * abs(b - a))
                count = min(count, (2 * x_max * (a + b)) // denom)
                if a % 2 == 1 and b % 2 == 1 and ((b - a) // 2) % 2 == 0:
                    ac += count
                else:
                    ac += count // 2
            b += 1
        a += 1
    b = 1
    while b * (b + 1) <= k_max:
        a = b + 1
        while a * b * max(1, (a - b) // 2) <= k_max:
            ell = (a - b) // math.gcd(a - b, 2)
            if a * b * ell <= k_max and math.gcd(a, b) == 1:
                count = k_max // (a * b * ell)
                denom = ell * ((a * a + b * b) * (a - b)
                               + a * b * (a + b))
                count = min(count, (2 * x_max * (a - b)) // denom)
                if a % 2 == 1 and b % 2 == 1 and ((a + b) // 2) % 2 == 0:
                    ab += count
                else:
                    ab += count // 2
            a += 1
        b += 1
    return ac, ab


def _count(k_max, x_max):
    # tau(2k^2), sigma(2k^2), tau((odd part of k)^2) and v2(k) for
    # all k <= k_max, by stripping prime factors up to 1000; the
    # remaining factor is 1 or a prime above 1000.
    rem = np.arange(k_max + 1, dtype=np.int64)
    rem[0] = 1
    tau = np.ones(k_max + 1, dtype=np.int64)
    sigma = np.ones(k_max + 1, dtype=np.int64)
    d_odd = np.ones(k_max + 1, dtype=np.int64)
    e2 = np.zeros(k_max + 1, dtype=np.int64)
    for p in _primes_upto(1000):
        idx = np.arange(p, k_max + 1, p)
        if len(idx) == 0:
            if p == 2:
                tau *= 2
                sigma *= 3
            continue
        f = np.zeros(len(idx), dtype=np.int64)
        temp = rem[idx].copy()
        while True:
            mask = temp % p == 0
            if not np.any(mask):
                break
            f[mask] += 1
            temp[mask] //= p
        rem[idx] = temp
        if p == 2:
            e2[idx] = f
            tau *= 2 * e2 + 2
            sigma *= np.left_shift(1, 2 * e2 + 2) - 1
        else:
            tau[idx] *= 2 * f + 1
            d_odd[idx] *= 2 * f + 1
            table = np.array([(p ** (2 * e + 1) - 1) // (p - 1)
                              for e in range(int(f.max()) + 1)],
                             dtype=np.int64)
            sigma[idx] *= table[f]
    mask = rem > 1
    tau[mask] *= 3
    d_odd[mask] *= 3
    sigma[mask] *= rem[mask] * rem[mask] + rem[mask] + 1
    ks = np.arange(k_max + 1, dtype=np.int64)
    sum_tau = int(tau[1:].sum())
    sum_sigma = int(sigma[1:].sum())
    sum_k_tau = int((ks[1:] * tau[1:]).sum())
    sum_d_odd = int(d_odd[1:].sum())
    sum_e_d_odd = int((e2[1:] * d_odd[1:]).sum())

    # r_s = least r with s | 2r^2, for s < 2*k_max.  With m = s for
    # odd s and m = s/2 for even s, r_s^2 = m * (squarefree kernel
    # of m); the kernel is obtained by dividing out square factors.
    s_max = 2 * k_max
    kernel = np.arange(s_max + 1, dtype=np.int64)
    kernel[0] = 1
    for p in _primes_upto(int(s_max ** 0.5) + 1):
        pe = p * p
        while pe <= s_max:
            kernel[pe::pe] //= p * p
            if pe > s_max // (p * p):
                break
            pe *= p * p
    m_arr = np.arange(s_max + 1, dtype=np.int64)
    prod = kernel * m_arr
    r_m = np.sqrt(prod.astype(np.float64)).astype(np.int64)
    r_m = np.where(r_m * r_m < prod, r_m + 1, r_m)
    r_m = np.where(r_m * r_m > prod, r_m - 1, r_m)
    m_of_s = np.where(m_arr % 2 == 1, m_arr, m_arr // 2)
    r_s = r_m[m_of_s]

    # Partial divisor sum, swapped over s = 2k^2/t < 2k: k runs over
    # multiples of r_s above s/2, and the inner sums are polynomial.
    s = m_arr[1:2 * k_max]
    r = r_s[1:2 * k_max]
    u_min = s // (2 * r) + 1
    u_max = k_max // r
    valid = u_max >= u_min
    s, r, u_min, u_max = s[valid], r[valid], u_min[valid], u_max[valid]

    def sum1(u):
        return u * (u + 1) // 2

    def sum2(u):
        return u * (u + 1) * (2 * u + 1) // 6

    s1 = sum1(u_max) - sum1(u_min - 1)
    s2 = sum2(u_max) - sum2(u_min - 1)
    partial = int(np.sum((2 * r * r * s2 - r * s * s1) // s))

    # Untruncated angle counts, summed over k.  The parity terms in
    # the per-pair formulas collapse to d_odd and 2*v2(k)*d_odd.
    sum_a = (sum_tau * x_max
             + (sum_k_tau - sum_sigma + sum_d_odd) // 2 - partial)
    sum_b = (sum_sigma + sum_k_tau
             - (sum_tau + 2 * sum_e_d_odd) // 2)

    # Correct pairs whose free-variable interval is truncated by the
    # bound x_max; such a pair has a divisor below d_small.
    if 2 * x_max > 3 * k_max:
        d_small = int(2 * k_max * k_max / ((2 * x_max - 3 * k_max) / 2)) + 3
    else:
        d_small = 2 * k_max
    d_small = min(d_small, 2 * k_max)
    corr_a = corr_b = 0
    for d in range(1, d_small + 1):
        rd = int(r_s[d])
        if rd > k_max:
            continue
        # Truncation needs the complementary divisor to be large,
        # which forces k above this threshold.
        thresh = d * max(0, 2 * x_max - 3 * k_max - 2 * d) // 4
        k_min = int(math.isqrt(thresh))
        start = max(rd, (k_min // rd + 1) * rd)
        kk = np.arange(start, k_max + 1, rd, dtype=np.int64)
        if len(kk) == 0:
            continue
        for orientation in range(2):
            if orientation == 0:
                ss = np.full(len(kk), d, dtype=np.int64)
                tt = 2 * kk * kk // d
            else:
                tt = np.full(len(kk), d, dtype=np.int64)
                ss = 2 * kk * kk // d
            length = 2 * x_max + kk - ss - 2 * np.maximum(tt - kk, 0)
            bad = length <= 0
            if np.any(bad):
                f_a = (x_max
                       + (kk[bad] - ss[bad]
                          + ((kk[bad] - ss[bad]) & 1)) // 2
                       - np.maximum(tt[bad] - kk[bad], 0))
                corr_a -= int(f_a.sum())
            total_d = ss + tt + 2 * kk
            low = np.maximum(-ss - kk + 1, total_d - 2 * x_max)
            high = np.minimum(tt + kk - 1, 2 * x_max - total_d)
            trunc = ((total_d > 2 * x_max)
                     | (total_d - 2 * x_max > -ss - kk + 1)
                     | (2 * x_max - total_d < tt + kk - 1))
            if np.any(trunc):
                lo, hi = low[trunc], high[trunc]
                par = (tt[trunc] - ss[trunc]) & 1
                first = np.where((lo & 1) == par, lo, lo + 1)
                actual = np.where(first > hi, 0, (hi - first) // 2 + 1)
                n_pts = ss[trunc] + tt[trunc] + 2 * kk[trunc] - 1
                f_b = n_pts // 2 + np.where(
                    (n_pts & 1) == 1, (tt[trunc] - kk[trunc]) & 1, 0)
                corr_b += int((actual - f_b).sum())
    sum_a += corr_a
    sum_b += corr_b

    ac, ab = _overlaps(k_max, x_max)
    return 2 * sum_a + sum_b - ac - 2 * ab


def solve():
    return _count(10 ** 6, 10 ** 9)


if __name__ == "__main__":
    print(solve())
