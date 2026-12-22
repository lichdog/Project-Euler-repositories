"""Problem 216: Count prime values of 2n^2 - 1 for n up to 50,000,000.
Approach: A prime divisor p of 2n^2 - 1 must be 1 or 7 modulo 8, and then n lies in one of two residue classes modulo p; find those roots for every such prime up to sqrt(2) * 50,000,000 (a single power for 7 mod 8, Tonelli-Shanks for 1 mod 8), mark the classes in buckets by prime size with numpy, and unmark the n where 2n^2 - 1 equals p itself.
Answer: 5437849
"""
import numpy as np
from math import isqrt

def solve():
    n_max = 50000000
    p_max = isqrt(2 * n_max * n_max - 1)
    size = (p_max + 1) // 2
    sieve = bytearray(b"\x01") * size
    sieve[0] = 0
    for i in range(3, isqrt(p_max) + 1, 2):
        if sieve[i // 2]:
            sieve[i * i // 2::i] = b"\x00" * len(sieve[i * i // 2::i])
    primes = np.nonzero(np.frombuffer(sieve, dtype=np.uint8))[0] * 2 + 1
    primes = primes[(primes % 8 == 1) | (primes % 8 == 7)]
    roots = []
    append = roots.append
    for p in primes.tolist():
        a = (p + 1) // 2  # inverse of 2 modulo p; root of a is wanted
        if p & 7 == 7:
            append(pow(a, (p + 1) // 4, p))
            continue
        pm1 = p - 1
        s = (pm1 & -pm1).bit_length() - 1
        q = pm1 >> s
        if p % 3 == 2:
            z = 3
        elif p % 5 in (2, 3):
            z = 5
        elif p % 7 in (3, 5, 6):
            z = 7
        elif p % 11 in (2, 6, 7, 8, 10):
            z = 11
        elif p % 13 in (2, 5, 6, 7, 8, 11):
            z = 13
        elif p % 17 in (3, 5, 6, 7, 10, 11, 12, 14):
            z = 17
        else:
            z = 19
            while pow(z, pm1 // 2, p) != pm1:
                z += 1
        c = pow(z, q, p)
        r = pow(a, (q + 1) // 2, p)
        tt = 2 * r * r % p
        m = s
        while tt != 1:
            i = 1
            t2 = tt * tt % p
            while t2 != 1:
                t2 = t2 * t2 % p
                i += 1
            b = pow(c, 1 << (m - i - 1), p)
            r = r * b % p
            c = b * b % p
            tt = tt * c % p
            m = i
        append(r)
    roots = np.array(roots, dtype=np.int64)
    p = primes.astype(np.int64)
    comp = np.zeros(n_max + 1, dtype=np.uint8)
    small = p <= 200000
    for pp, root in zip(p[small].tolist(), roots[small].tolist()):
        if root <= n_max:
            comp[root::pp] = 1
        if pp - root <= n_max:
            comp[pp - root::pp] = 1
    for lo, hi in ((200000, 2000000), (2000000, 20000000), (20000000, p_max + 1)):
        sel = (p > lo) & (p <= hi)
        pp = p[sel]
        for root in (roots[sel], pp - roots[sel]):
            pos = root.copy()
            while True:
                valid = pos <= n_max
                if not valid.any():
                    break
                comp[pos[valid]] = 1
                pos += pp
    n0 = np.minimum(roots, p - roots)
    comp[n0[2 * n0 * n0 - 1 == p]] = 0
    return n_max - 1 - int(comp[2:].sum())
if __name__ == "__main__":
    print(solve())
