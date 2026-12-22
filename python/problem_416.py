"""Problem 416: Frog round trips visiting all but at most one square.
https://projecteuler.net/problem=416
Approach: The 2m one-way trips are paths with steps 1..3; scanning squares
left to right, a path is described by the age of its last visited square
(0,1 or 2), so the joint state is the counts of paths of each age.  The
transition matrix for steps where some path visits the new square, plus
the single allowed missed square, is exponentiated in block form modulo
10^9, with matrix products split into 15-bit chunks to stay exact.
"""
import numpy as np

MOD = 10 ** 9

def _mat_mul(A, B):
    """Matrix product modulo MOD via 15-bit splitting (exact in int64)."""
    A0 = A & 32767
    A1 = A >> 15
    B0 = B & 32767
    B1 = B >> 15
    return (A0 @ B0 + ((A0 @ B1 + A1 @ B0) << 15)
            + ((A1 @ B1) << 30)) % MOD

def _vec_mul(v, A):
    v0 = v & 32767
    v1 = v >> 15
    A0 = A & 32767
    A1 = A >> 15
    return (v0 @ A0 + ((v0 @ A1 + v1 @ A0) << 15)
            + ((v1 @ A1) << 30)) % MOD

def F(m, n):
    paths = 2 * m
    D = n - 1
    if D == 0:
        return 1
    # States (c0,c1,c2) with c0+c1+c2 = paths.
    states = [(c0, c1, paths - c0 - c1)
              for c0 in range(paths + 1)
              for c1 in range(paths + 1 - c0)]
    index = {s: i for i, s in enumerate(states)}
    size = len(states)
    from math import comb
    # T0: transitions to a visited square (c0' > 0).
    # Tm: transitions to a missed square (c0' = 0).
    T0 = np.zeros((size, size), dtype=np.int64)
    Tm = np.zeros((size, size), dtype=np.int64)
    for (c0, c1, c2), i in index.items():
        # Choose how many of the c0 paths and c1 paths visit next square;
        # all c2 paths must visit it.
        for v0 in range(c0 + 1):
            for v1 in range(c1 + 1):
                c0n = v0 + v1 + c2
                c1n = c0 - v0
                c2n = c1 - v1
                ways = comb(c0, v0) * comb(c1, v1)
                j = index[(c0n, c1n, c2n)]
                if c0n > 0:
                    T0[i, j] = (T0[i, j] + ways) % MOD
                else:
                    Tm[i, j] = (Tm[i, j] + ways) % MOD
    # Block exponentiation: maintain A = T0^len and
    # B = sum over the position of the single missed square within a
    # block of length len of T0^t Tm T0^(len-1-t).
    # Vectors v0 (no miss yet) and v1 (miss used).
    v0 = np.zeros(size, dtype=np.int64)
    v0[index[(paths, 0, 0)]] = 1
    v1 = np.zeros(size, dtype=np.int64)
    A = T0.copy()
    B = Tm.copy()
    length = 1
    steps = D
    while steps:
        if steps & 1:
            # Apply a block of length `length` to the vectors.
            v1 = (_vec_mul(v1, A) + _vec_mul(v0, B)) % MOD
            v0 = _vec_mul(v0, A)
        steps >>= 1
        if steps:
            # Double the block: B' = A B + B A, A' = A A.
            B = (_mat_mul(A, B) + _mat_mul(B, A)) % MOD
            A = _mat_mul(A, A)
            length *= 2
    final = index[(paths, 0, 0)]
    return int((v0[final] + v1[final]) % MOD)

def solve():
    return F(10, 10 ** 12)

if __name__ == "__main__":
    print(solve())
