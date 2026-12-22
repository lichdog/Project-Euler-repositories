"""Problem 412: Numberings of an L-shaped grid (gnomon) modulo 76543217.
https://projecteuler.net/problem=412
Approach: The numberings are standard Young tableaux of the shape with
m-n rows of length m and n rows of length m-n, counted by the hook-length
formula.  Prime exponents in the factorial numerator and in the hook
product (whose value counts come from three rectangular blocks) give the
result modulo the prime 76543217.
"""
import numpy as np

MOD = 76543217

def _hook_counts(m, n):
    """counts[h] = number of cells with hook length h, for the shape."""
    a = m - n  # rows of length m; also columns of height m
    counts = np.zeros(2 * m + 1, dtype=np.int64)
    # Three blocks; in each, hook = C - (i+j) for i in [0,A), j in [0,B).
    blocks = [
        (a, a, 2 * m - 1),        # top-left
        (a, n, m - 1),            # top-right
        (n, a, m - 1),            # bottom-left
    ]
    for A, B, C in blocks:
        if A == 0 or B == 0:
            continue
        # Distribution of i+j: convolution of uniform distributions.
        dist = np.convolve(np.ones(A, dtype=np.int64),
                           np.ones(B, dtype=np.int64))
        for s, cnt in enumerate(dist):
            h = C - s
            if h >= 1:
                counts[h] += cnt
    return counts

def _primes_upto(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return np.flatnonzero(sieve)

def LC(m, n, mod=MOD):
    total_cells = m * m - n * n
    counts = _hook_counts(m, n)
    result = 1
    for p in _primes_upto(total_cells):
        p = int(p)
        # Exponent of p in total_cells! by Legendre's formula.
        e = 0
        q = total_cells
        while q:
            q //= p
            e += q
        # Subtract exponents from hook lengths (only h <= 2m matter).
        if p <= 2 * m:
            for hh in range(p, 2 * m + 1, p):
                if counts[hh]:
                    v = 0
                    t = hh
                    while t % p == 0:
                        t //= p
                        v += 1
                    e -= int(counts[hh]) * v
        if e:
            result = result * pow(p, e, mod) % mod
    return result

def solve():
    return LC(10000, 5000)

if __name__ == "__main__":
    print(solve())
