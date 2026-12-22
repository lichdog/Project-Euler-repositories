"""Problem 437: Sum of primes below 10^8 having a Fibonacci primitive root.
https://projecteuler.net/problem=437
Approach: Such a prime must split 5 (p = +/-1 mod 5, or p = 5); compute sqrt(5) mod p for all candidates by vectorised Tonelli-Shanks, form both roots of x^2 = x + 1, and test primitivity against the distinct prime factors of p - 1 obtained from a smallest-prime-factor sieve.
"""
from math import isqrt
import numpy as np


def _powmod(base, exp, mod):
    result = np.ones_like(mod)
    b = np.broadcast_to(base, mod.shape).astype(np.int64) % mod
    e = exp.copy()
    while np.any(e):
        result = np.where(e & 1, (result * b) % mod, result)
        b = (b * b) % mod
        e >>= 1
    return result


def _sqrt5(p):
    sqrt5 = np.empty_like(p)
    x = p - 1
    s = np.zeros_like(p)
    while True:
        mask = x % 2 == 0
        if not np.any(mask):
            break
        s[mask] += 1
        x[mask] //= 2
    q_odd = x
    # s = 1: p = 3 mod 4
    mask = s == 1
    if np.any(mask):
        sqrt5[mask] = _powmod(5, (p[mask] + 1) // 4, p[mask])
    # s = 2: p = 5 mod 8
    mask = s == 2
    if np.any(mask):
        pp = p[mask]
        r = _powmod(5, (pp + 3) // 8, pp)
        bad = (r * r) % pp != 5
        if np.any(bad):
            r[bad] = r[bad] * _powmod(2, (pp[bad] - 1) // 4, pp[bad]) % pp[bad]
        sqrt5[mask] = r
    # s >= 3: Tonelli-Shanks, grouped by s
    for s_val in range(3, int(s.max()) + 1):
        mask = s == s_val
        if not np.any(mask):
            continue
        pp = p[mask]
        qq = q_odd[mask]
        z = np.zeros_like(pp)
        remaining = np.arange(len(pp))
        a = 2
        while len(remaining):
            leg = _powmod(a, (pp[remaining] - 1) // 2, pp[remaining])
            hit = leg == pp[remaining] - 1
            z[remaining[hit]] = a
            remaining = remaining[~hit]
            a += 1
        c = _powmod(z, qq, pp)
        r = _powmod(5, (qq + 1) // 2, pp)
        t = _powmod(5, qq, pp)
        m = np.full(len(pp), s_val, dtype=np.int64)
        while np.any(t != 1):
            active = np.flatnonzero(t != 1)
            pa = pp[active]
            tt = t[active] * t[active] % pa
            i_val = np.ones(len(active), dtype=np.int64)
            while np.any(tt != 1):
                step = tt != 1
                i_val[step] += 1
                tt[step] = tt[step] * tt[step] % pa[step]
            b = c[active].copy()
            e = m[active] - i_val - 1
            while np.any(e > 0):
                step = e > 0
                b[step] = b[step] * b[step] % pa[step]
                e[step] -= 1
            r[active] = r[active] * b % pa
            c[active] = b * b % pa
            t[active] = t[active] * c[active] % pa
            m[active] = i_val
        sqrt5[mask] = r
    return sqrt5


def _spf(limit, primes):
    spf = np.zeros(limit + 1, dtype=np.int32)
    root = isqrt(limit)
    for p in primes[primes <= root]:
        p = int(p)
        seg = spf[p::p]
        spf[p::p] = np.where(seg == 0, p, seg)
    idx = np.flatnonzero(spf == 0)
    spf[idx] = idx.astype(np.int32)
    spf[1] = 1
    return spf


def solve(limit=10 ** 8):
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8)).astype(np.int64)
    cand = primes[(primes > 5) & ((primes % 5 == 1) | (primes % 5 == 4))]
    sqrt5 = _sqrt5(cand)
    inv2 = (cand + 1) // 2
    g1 = (1 + sqrt5) * inv2 % cand
    g2 = (1 - sqrt5) % cand * inv2 % cand
    # Distinct prime factor events of p - 1.
    spf = _spf(limit, primes)
    rem = cand - 1
    prev_q = np.zeros(len(cand), dtype=np.int64)
    event_idx = []
    event_q = []
    active = np.arange(len(cand))
    while len(active):
        rem_active = rem[active]
        q = spf[rem_active].astype(np.int64)
        distinct = q != prev_q[active]
        event_idx.append(active[distinct])
        event_q.append(q[distinct])
        prev_q[active] = q
        rem[active] = rem_active // q
        active = active[rem[active] > 1]
    event_idx = np.concatenate(event_idx)
    event_q = np.concatenate(event_q)
    # Test q = 2 first.
    legendre = _powmod(g1, (cand - 1) // 2, cand)
    pass2 = legendre != 1
    alive1 = pass2.copy()
    alive2 = np.where(cand % 4 == 3, ~pass2, pass2)
    odd = event_q > 2
    idx_odd = event_idx[odd]
    q_odd_events = event_q[odd]
    for g, alive in ((g1, alive1), (g2, alive2)):
        sel = alive[idx_odd]
        idx_sel = idx_odd[sel]
        if len(idx_sel):
            vals = _powmod(g[idx_sel], (cand[idx_sel] - 1) // q_odd_events[sel], cand[idx_sel])
            alive[idx_sel[vals == 1]] = False
    return int(np.sum(cand[alive1 | alive2], dtype=np.int64) + 5)


if __name__ == "__main__":
    print(solve())
