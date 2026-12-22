"""Problem 457: Sum over primes up to ten million of the least positive root of x^2-3x-1 modulo p^2, or zero when none exists.
https://projecteuler.net/problem=457
Approach: The discriminant is 13, so a root modulo p exists exactly for p mod 13 in {1,3,4,9,10,12} (apart from p=2,13, which give no root modulo p^2).  Square roots of 13 modulo all such primes are computed simultaneously with vectorised Tonelli-Shanks arithmetic, then lifted to modulo p^2 by one Hensel step; the two roots sum to 3 modulo p^2.
Answer: {ans}
"""
import numpy as np

def _primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit + 1:step] = b"\x00" * ((limit - start) // step + 1)
    return np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8)).astype(np.int64)

def _powmod(base, exp, mod):
    """Vectorised modular exponentiation; base/exp/mod are int64 arrays."""
    result = np.ones_like(mod)
    b = np.mod(base, mod)
    e = exp.copy()
    while np.any(e):
        odd = (e & 1) == 1
        result = np.where(odd, (result * b) % mod, result)
        e >>= 1
        if np.any(e):
            b = (b * b) % mod
    return result

def _sqrt13(p):
    """sqrt(13) modulo each prime in p, assuming it exists."""
    # p - 1 = q * 2^s with q odd.
    q = p - 1
    s = np.zeros_like(p)
    while True:
        even = (q & 1) == 0
        if not np.any(even):
            break
        q = np.where(even, q // 2, q)
        s = s + even
    # Smallest quadratic non-residue z for each p (2, 3, ... in turn).
    z = np.full_like(p, 2)
    unresolved = np.ones(len(p), dtype=bool)
    cand = 2
    while np.any(unresolved):
        idx = np.flatnonzero(unresolved)
        leg = _powmod(np.full(len(idx), cand, dtype=np.int64), (p[idx] - 1) // 2, p[idx])
        found = leg == p[idx] - 1
        z[idx[found]] = cand
        unresolved[idx[found]] = False
        cand += 1
    c = _powmod(z, q, p)
    r = _powmod(np.full_like(p, 13), (q + 1) // 2, p)
    t = _powmod(np.full_like(p, 13), q, p)
    m = s.copy()
    while True:
        active = t != 1
        if not np.any(active):
            break
        # Least i >= 1 with t^(2^i) = 1, for active entries.
        i = np.ones_like(p)
        t2 = (t * t) % p
        searching = active & (t2 != 1)
        while np.any(searching):
            i = np.where(searching, i + 1, i)
            t2 = np.where(searching, (t2 * t2) % p, t2)
            searching = active & (t2 != 1)
        # b = c^(2^(m-i-1))
        shift = np.maximum(m - i - 1, 0)
        b = c.copy()
        max_shift = int(shift.max()) if len(shift) else 0
        for bit in range(max_shift):
            b = np.where(shift > bit, (b * b) % p, b)
        b = np.where(active, b, 1)
        r = np.where(active, (r * b) % p, r)
        c = np.where(active, (b * b) % p, c)
        t = np.where(active, (t * c) % p, t)
        m = np.where(active, i, m)
    return r

def solve(limit=10 ** 7):
    primes = _primes(limit)
    keep = np.isin(primes % 13, [1, 3, 4, 9, 10, 12])
    p = primes[keep]
    if len(p) == 0:
        return 0
    s = _sqrt13(p)
    inv2 = (p + 1) // 2
    n0 = ((3 + s) % p) * inv2 % p
    f = n0 * n0 - 3 * n0 - 1
    assert np.all(f % p == 0)
    inv_s = _powmod(s, p - 2, p)
    t = (-(f // p) % p) * inv_s % p
    root = n0 + t * p
    other = (3 - root) % (p * p)
    least = np.minimum(root, other)
    return int(np.sum(least, dtype=object))

if __name__ == "__main__":
    print(solve())
