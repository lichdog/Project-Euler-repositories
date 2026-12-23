"""Problem 543: Sum of S(F(k)) for Fibonacci numbers F(3)..F(44), where S counts prime-sum representations.
https://projecteuler.net/problem=543
Approach: For k >= 3 every i >= 2k is a sum of k primes (reduce to Goldbach, verified far beyond this range); k = 2 needs i even or i-2 prime, and k = 1 needs i prime, so only pi(x) is required, via Lehmer's algorithm.
"""
from functools import lru_cache
from math import isqrt

import numpy as np

MAX = 1_000_000
_sieve = bytearray(b"\x01") * (MAX + 1)
_sieve[0:2] = b"\x00\x00"
for _i in range(2, isqrt(MAX) + 1):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * ((MAX - _i * _i) // _i + 1)
PRIMES = [i for i in range(2, MAX + 1) if _sieve[i]]
PI_SMALL = np.cumsum(np.frombuffer(bytes(_sieve), dtype=np.uint8)).tolist()

# phi(x, a) for a <= 6 is periodic with period 2*3*5*7*11*13.
_PHI_N = 30030
_PHI_TABLE = [[0] * (_PHI_N + 1) for _ in range(7)]
for _i in range(_PHI_N + 1):
    _PHI_TABLE[0][_i] = _i
for _a in range(1, 7):
    _p = PRIMES[_a - 1]
    _prev, _cur = _PHI_TABLE[_a - 1], _PHI_TABLE[_a]
    for _i in range(_PHI_N + 1):
        _cur[_i] = _prev[_i] - _prev[_i // _p]


@lru_cache(maxsize=None)
def _phi(x, a):
    if a <= 6:
        return (x // _PHI_N) * _PHI_TABLE[a][_PHI_N] + _PHI_TABLE[a][x % _PHI_N]
    if PRIMES[a - 1] >= x:
        return 1
    return _phi(x, a - 1) - _phi(x // PRIMES[a - 1], a - 1)


def _iroot(x, k):
    r = round(x ** (1.0 / k))
    while (r + 1) ** k <= x:
        r += 1
    while r**k > x:
        r -= 1
    return r


@lru_cache(maxsize=None)
def pi(x):
    if x < MAX:
        return PI_SMALL[x]
    a = pi(_iroot(x, 4))
    b = pi(isqrt(x))
    c = pi(_iroot(x, 3))
    total = _phi(x, a) + (b + a - 2) * (b - a + 1) // 2
    for i in range(a, b):
        w = x // PRIMES[i]
        total -= pi(w)
        if i < c:
            lim = pi(isqrt(w))
            for j in range(i, lim):
                total -= pi(w // PRIMES[j]) - j
    return total


def S(n):
    # k = 1: i prime.  k = 2: i even (>= 4, Goldbach) or i - 2 an odd prime.
    total = pi(n)
    if n >= 4:
        total += n // 2 - 1
    if n >= 5:
        total += pi(n - 2) - 1
    # k >= 3: every i with 2k <= i <= n works.
    kmax = n // 2
    if kmax >= 3:
        # Sum_{k=3}^{kmax} (n - 2k + 1), an arithmetic series.
        terms = kmax - 2
        total += terms * (n + 1) - (3 + kmax) * terms
    return total


def solve():
    fibs = [0, 1]
    while len(fibs) <= 44:
        fibs.append(fibs[-1] + fibs[-2])
    return sum(S(fibs[k]) for k in range(3, 45))


if __name__ == "__main__":
    print(solve())
