"""Problem 411: Longest uphill path through stations (2^i mod n, 3^i mod n).
https://projecteuler.net/problem=411
Approach: The station sequence is eventually periodic with period the lcm
of the orders of 2 modulo the odd part of n and of 3 modulo n with its
3-part removed, so only that many stations need generating (in NumPy
blocks).  Sorting stations by x then y reduces the problem to a longest
non-decreasing subsequence in y, found by patience sorting.
"""
from array import array
from bisect import bisect_right
from math import gcd
import numpy as np

def _factorize(n):
    fac = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fac[d] = fac.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    return fac

def _order(a, mod):
    """Multiplicative order of a modulo mod (gcd(a,mod)=1, mod>1)."""
    if mod == 1:
        return 1
    phi = mod
    for p in _factorize(mod):
        phi = phi // p * (p - 1)
    order = phi
    for p in _factorize(phi):
        while order % p == 0 and pow(a, order // p, mod) == 1:
            order //= p
    return order

def _station_count(n):
    """Number of initial terms i=0,1,... that contain every station."""
    if n == 1:
        return 1
    odd = n
    e2 = 0
    while odd % 2 == 0:
        odd //= 2
        e2 += 1
    m3 = n
    e3 = 0
    while m3 % 3 == 0:
        m3 //= 3
        e3 += 1
    o2 = _order(2, odd)
    o3 = _order(3, m3)
    period = o2 // gcd(o2, o3) * o3
    return min(2 * n + 1, max(e2, e3) + period)

def S(n):
    if n == 1:
        return 1
    m = _station_count(n)
    block = 65536
    pow2_block = np.empty(block, dtype=np.int64)
    pow3_block = np.empty(block, dtype=np.int64)
    x = y = 1 % n
    for i in range(block):
        pow2_block[i] = x
        pow3_block[i] = y
        x = x * 2 % n
        y = y * 3 % n
    xs = np.empty(m, dtype=np.int64)
    ys = np.empty(m, dtype=np.int64)
    for start in range(0, m, block):
        end = min(m, start + block)
        size = end - start
        xs[start:end] = pow2_block[:size] * pow(2, start, n) % n
        ys[start:end] = pow3_block[:size] * pow(3, start, n) % n
    key = xs * n + ys
    del xs, ys
    key.sort()
    # Deduplicate stations.
    keep = np.empty(key.size, dtype=bool)
    keep[0] = True
    keep[1:] = key[1:] != key[:-1]
    y_sorted = array('i', (key[keep] % n).astype(np.int32).tobytes())
    del key
    tails = []
    for y in y_sorted:
        pos = bisect_right(tails, y)
        if pos == len(tails):
            tails.append(y)
        else:
            tails[pos] = y
    return len(tails)

def solve():
    return sum(S(k ** 5) for k in range(1, 31))

if __name__ == "__main__":
    print(solve())
