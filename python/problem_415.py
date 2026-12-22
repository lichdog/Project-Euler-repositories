"""Problem 415: Titanic sets in an (N+1)x(N+1) grid, N=10^11, modulo 10^8.
https://projecteuler.net/problem=415
Approach: By Sylvester-Gallai the non-titanic sets are the empty set,
singletons and collinear sets of size at least 3.  Collinear sets are
counted by extreme endpoints, giving a sum over m of C_m A_m where
A_m counts point pairs congruent modulo m and C is the Moebius transform
of 2^{g-1}-1.  Small m are handled by a divisor convolution in blocks;
large m are grouped by floor(M/m), needing prefix moments of C_m, which
are evaluated through summatory Moebius moments (Du Jiao recursion) and
the eventual periodicity of (2^{g-1}-1)g^k modulo 2*10^8.
"""
import os
from math import isqrt
from multiprocessing import Pool
import numpy as np

MOD = 10 ** 8
MOD2 = 2 * MOD
_PERIOD = 1_562_500

_MU = None
_F = None
_M = None

def _mu_upto(B):
    sieve = np.ones(B + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, isqrt(B) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    mu = np.ones(B + 1, dtype=np.int8)
    mu[0] = 0
    rem = np.arange(B + 1, dtype=np.int32)
    for p in np.flatnonzero(sieve[:isqrt(B) + 1]):
        p = int(p)
        mu[p::p] *= -1
        if p * p <= B:
            mu[p * p::p * p] = 0
        q = p
        while q <= B:
            rem[q::q] //= p
            if q > B // p:
                break
            q *= p
    # Remaining factor is 1, a prime, or a product of two distinct
    # primes larger than sqrt(B).
    mask = (rem > 1) & sieve[rem]
    mu[mask] *= -1
    if B >= 1:
        mu[1] = 1
    return mu

def _f_upto(B):
    """f[g] = (2^{g-1}-1) mod MOD for g=0..B (f[0]=0)."""
    f = np.zeros(B + 1, dtype=np.int32)
    if B == 0:
        return f
    small = min(B, 8)
    for g in range(1, small + 1):
        f[g] = (2 ** (g - 1) - 1) % MOD
    if B > 8:
        period = 312_500
        vals = np.empty(period, dtype=np.int32)
        pow2 = pow(2, 8, MOD)
        for i in range(period):
            vals[i] = (pow2 - 1) % MOD
            pow2 = pow2 * 2 % MOD
        reps = (B - 8 + period - 1) // period
        f[9:] = np.tile(vals, reps)[:B - 8]
    return f

def _A_values(m, M):
    q = M // m
    term1 = (M % MOD2) * ((2 * q + 1) % MOD2) % MOD2
    qq = (q % MOD2) * ((q + 1) % MOD2) % MOD2
    term2 = qq * (m % MOD2) % MOD2
    Lmod = (term1 - term2) % MOD2
    return ((Lmod * Lmod - (M % MOD2) ** 2) % MOD2) // 2

def _direct_block(bounds):
    lo, hi = bounds
    B = _F.size - 1
    G0 = isqrt(B) + 1
    C = np.zeros(hi - lo + 1, dtype=np.int64)
    for g in range(1, G0 + 1):
        start = ((lo + g - 1) // g) * g
        if start > hi:
            continue
        d_lo, d_hi = start // g, hi // g
        C[start - lo::g] += int(_F[g]) * _MU[d_lo:d_hi + 1].astype(np.int64)
    for d in range(1, G0 + 1):
        if _MU[d] == 0:
            continue
        start = max(lo, d * (G0 + 1))
        start = ((start + d - 1) // d) * d
        if start > hi:
            continue
        g_lo, g_hi = start // d, hi // d
        C[start - lo::d] += int(_MU[d]) * _F[g_lo:g_hi + 1].astype(np.int64)
    C %= MOD
    m = np.arange(lo, hi + 1, dtype=np.int64)
    A = _A_values(m, _M)
    return int(np.sum(C * A % MOD, dtype=np.int64) % MOD)

def _intervals(X):
    """Partition [1,X] into intervals where floor(X/d) is constant."""
    s = isqrt(X)
    l1 = np.arange(1, s + 1, dtype=np.int64)
    q1 = X // l1
    q2 = np.arange(1, X // (s + 1) + 1, dtype=np.int64)
    l2 = X // (q2 + 1) + 1
    r2 = X // q2
    keep = l2 <= r2
    l = np.concatenate([l1, l2[keep]])
    r = np.concatenate([l1, r2[keep]])
    q = np.concatenate([q1, q2[keep]])
    return l, r, q

class _Summatory:
    """Prefix moments of C_m modulo MOD2, via Moebius moments."""
    def __init__(self, B, mu):
        self.B = B
        self.prefix = []
        for k in range(3):
            pref = np.zeros(B + 1, dtype=np.int32)
            running = 0
            chunk = 1_000_000
            for lo in range(1, B + 1, chunk):
                hi = min(B, lo + chunk - 1)
                d = np.arange(lo, hi + 1, dtype=np.int64)
                vals = mu[lo:hi + 1].astype(np.int64)
                if k:
                    vals = vals * ((d % MOD2) ** k % MOD2)
                csum = np.cumsum(vals, dtype=np.int64)
                pref[lo:hi + 1] = (running + csum) % MOD2
                running = int(pref[hi])
            self.prefix.append(pref)
        # Period prefix sums of (2^{g-1}-1) g^k modulo MOD2, g>=10.
        self.small_inner = [[0] * 10 for _ in range(3)]
        for g in range(1, 10):
            base = (2 ** (g - 1) - 1) % MOD2
            for k in range(3):
                self.small_inner[k][g] = (
                    self.small_inner[k][g - 1] + base * g ** k) % MOD2
        self.period_prefix = [np.zeros(_PERIOD + 1, dtype=np.int64)
                              for _ in range(3)]
        pow2 = pow(2, 9, MOD2)
        running = [0, 0, 0]
        for i in range(_PERIOD):
            g = 10 + i
            base = (pow2 - 1) % MOD2
            gmod = g % MOD2
            running[0] = (running[0] + base) % MOD2
            running[1] = (running[1] + base * gmod) % MOD2
            running[2] = (running[2] + base * gmod % MOD2 * gmod) % MOD2
            for k in range(3):
                self.period_prefix[k][i + 1] = running[k]
            pow2 = pow2 * 2 % MOD2
        self.period_sum = running[:]
        self.large_args = np.empty(0, dtype=np.int64)
        self.large_values = [np.empty(0, dtype=np.int64) for _ in range(3)]

    def F_values(self, k, args):
        result = np.empty(args.shape, dtype=np.int64)
        mask = args <= self.B
        result[mask] = self.prefix[k][args[mask]]
        if (~mask).any():
            pos = np.searchsorted(self.large_args, args[~mask])
            result[~mask] = self.large_values[k][pos]
        return result

    @staticmethod
    def S_values(k, q):
        if k == 0:
            return q % MOD2
        if k == 1:
            mod = 2 * MOD2
            qmod = q % mod
            return (qmod * (qmod + 1) % mod) // 2
        mod = 6 * MOD2
        qmod = q % mod
        num = (qmod * (qmod + 1) % mod) * ((2 * qmod + 1) % mod) % mod
        return num // 6

    def prepare_large(self, X_values):
        needed = set()
        for X in X_values:
            l, r, _ = _intervals(X)
            for arr in (r, l - 1):
                needed.update(int(x) for x in arr[arr > self.B])
        # Closure under interval endpoints.
        queue = list(needed)
        seen = set(needed)
        while queue:
            t = queue.pop()
            l, r, _ = _intervals(t)
            for arr in (r, l - 1):
                for x in arr[(arr > self.B) & (arr < t)]:
                    x = int(x)
                    if x not in seen:
                        seen.add(x)
                        queue.append(x)
        self.large_args = np.array(sorted(seen), dtype=np.int64)
        self.large_values = [np.zeros(self.large_args.size, dtype=np.int64)
                             for _ in range(3)]
        for idx, t in enumerate(self.large_args):
            t = int(t)
            l, r, q = _intervals(t)
            last = r == t
            l_last = int(l[last][0])
            keep = ~last
            l, r, q = l[keep], r[keep], q[keep]
            for k in range(3):
                diff = (self.F_values(k, r)
                        - self.F_values(k, l - 1)) % MOD2
                other = int(np.sum(diff * self.S_values(k, q) % MOD2,
                                   dtype=np.int64) % MOD2)
                f_last = int(self.F_values(k, np.array([l_last - 1]))[0])
                self.large_values[k][idx] = (1 - other + f_last) % MOD2

    def inner_values(self, k, Y):
        result = np.empty(Y.shape, dtype=np.int64)
        mask = Y < 10
        if mask.any():
            result[mask] = np.array(self.small_inner[k],
                                    dtype=np.int64)[Y[mask]]
        if (~mask).any():
            y = Y[~mask] - 9
            result[~mask] = (
                self.small_inner[k][9]
                + (y // _PERIOD) % MOD2 * self.period_sum[k]
                + self.period_prefix[k][y % _PERIOD]) % MOD2
        return result

    def prefix_moments(self, X):
        l, r, q = _intervals(X)
        moments = []
        for k in range(3):
            diff = (self.F_values(k, r) - self.F_values(k, l - 1)) % MOD2
            moments.append(int(np.sum(
                diff * self.inner_values(k, q) % MOD2,
                dtype=np.int64) % MOD2))
        return moments

def solve(N=10 ** 11, threshold=10 ** 8):
    global _MU, _F, _M
    M = N + 1
    B = min(threshold, M)
    _M = M
    _MU = _mu_upto(B)
    _F = _f_upto(B)
    workers = min(4, os.cpu_count() or 1)
    if workers == 1 or B < 1_000_000:
        collinear = _direct_block((1, B))
    else:
        bounds = []
        step = B // (workers * 4) + 1
        for lo in range(1, B + 1, step):
            bounds.append((lo, min(B, lo + step - 1)))
        with Pool(workers) as pool:
            collinear = sum(pool.map(_direct_block, bounds)) % MOD
    if B < M:
        summatory = _Summatory(B, _MU)
        q_max = M // (B + 1)
        intervals = []
        X_values = set()
        for q in range(1, q_max + 1):
            lo = max(B, M // (q + 1))
            hi = M // q
            if hi > lo:
                intervals.append((q, lo, hi))
                X_values.add(lo)
                X_values.add(hi)
        summatory.prepare_large(sorted(X_values))
        moments = {X: summatory.prefix_moments(X) for X in X_values}
        for q, lo, hi in intervals:
            diff = [(moments[hi][k] - moments[lo][k]) % MOD2
                    for k in range(3)]
            numerator = (
                (q * (q + 1)) ** 2 % MOD2 * diff[2]
                - 2 * (M % MOD2) * (2 * q + 1) % MOD2 * (q * (q + 1) % MOD2)
                % MOD2 * diff[1]
                + (M % MOD2) ** 2 % MOD2 * ((2 * q + 1) ** 2 - 1) % MOD2
                * diff[0]) % MOD2
            collinear = (collinear + numerator // 2) % MOD
    return (pow(2, M * M, MOD) - 1 - M * M - collinear) % MOD

if __name__ == "__main__":
    print(solve())
