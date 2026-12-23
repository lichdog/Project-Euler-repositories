"""Project Euler 808: sum of the first fifty reversible prime squares.
https://projecteuler.net/problem=808

Approach: sieve primes up to 5*10^7 with NumPy, square them, reverse the
decimal digits vectorially, and keep squares whose reverse is again the
square of a prime (integer square root plus the sieve).  Exactly fifty
such squares occur below the bound, so their sum is the answer.

Answer: 3807504276997394
"""
import numpy as np


def solve(limit=50_000_000):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = False
    primes = np.flatnonzero(sieve).astype(np.int64)
    sq = primes * primes
    rev = np.zeros_like(sq)
    x = sq.copy()
    while np.any(x > 0):
        active = x > 0
        rev = np.where(active, rev * 10 + x % 10, rev)
        x = np.where(active, x // 10, 0)
    r = np.sqrt(rev.astype(np.float64)).astype(np.int64)
    for _ in range(3):
        r = np.where((r + 1) * (r + 1) <= rev, r + 1, r)
        r = np.where(r * r > rev, r - 1, r)
    mask = (r * r == rev) & (rev != sq)
    cand = sq[mask]
    cand = np.sort(cand[sieve[r[mask]]])
    ans = int(cand[:50].sum())
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
