"""Problem 261: Sum the square-pivots up to 10^10.
Approach: The defining equation reduces to k=m(s+1)+sqrt(m(m+1)s(s+1)) with
s>=m, so m(m+1) and s(s+1) must have the same squarefree part.  Small s are
enumerated directly with a vectorised squarefree-part sieve; larger s for
small m come from powers of the fundamental solution of a Pell equation.
Answer: 238890850232021
"""
from collections import defaultdict
from math import isqrt

import numpy as np


def squarefree_parts(limit):
    remaining = np.arange(limit + 1, dtype=np.int64)
    squarefree = np.ones(limit + 1, dtype=np.int64)
    root = isqrt(limit)
    sieve = bytearray(b"\x01") * (root + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(root) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    for p in range(2, root + 1):
        if not sieve[p]:
            continue
        index = np.arange(p, limit + 1, p)
        sub = remaining[index]
        while True:
            divisible = sub % p == 0
            if not divisible.any():
                break
            sub[divisible] //= p
            j = index[divisible]
            squarefree[j] = np.where(squarefree[j] % p == 0,
                                     squarefree[j] // p, squarefree[j] * p)
        remaining[index] = sub
    squarefree = np.where(remaining > 1, squarefree * remaining, squarefree)
    squarefree[0] = 0
    return squarefree


def solve():
    limit = 10 ** 10
    m_max = 0
    while 2 * (m_max + 1) * (m_max + 2) <= limit:
        m_max += 1
    sf = squarefree_parts(m_max + 1)
    groups = defaultdict(list)
    for m in range(1, m_max + 1):
        groups[int(sf[m] * sf[m + 1])].append(m)
    pivots = {2 * m * (m + 1) for m in range(1, m_max + 1)}
    s_limit = 2_500_000
    sf2 = squarefree_parts(s_limit + 1)
    f = sf2[1:s_limit + 1] * sf2[2:s_limit + 2]
    for s in range(1, s_limit + 1):
        ms = groups.get(int(f[s - 1]))
        if not ms:
            continue
        for m in ms:
            if m >= s:
                continue
            k = m * (s + 1) + isqrt(m * (m + 1) * s * (s + 1))
            if k <= limit:
                pivots.add(k)
    for u, ms in groups.items():
        small = [m for m in ms if m <= 2000]
        if not small:
            continue
        s1 = min(ms)
        w1 = isqrt(s1 * (s1 + 1) // u)
        x1, y1 = 2 * s1 + 1, 2 * w1
        x, y = x1, y1
        while True:
            s = (x - 1) // 2
            if s > s_limit:
                for m in small:
                    if m < s:
                        k = m * (s + 1) + isqrt(m * (m + 1) * s * (s + 1))
                        if k <= limit:
                            pivots.add(k)
            if s >= limit // (2 * min(small)):
                break
            x, y = x * x1 + y * y1 * u, x * y1 + y * x1
    return sum(pivots)


if __name__ == "__main__":
    print(solve())
