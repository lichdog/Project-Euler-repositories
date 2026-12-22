"""Problem 408: Admissible lattice paths avoiding points with square coordinates.
https://projecteuler.net/problem=408
Approach: Inadmissible points are (i^2,j^2) with i^2+j^2 a perfect square.
Inclusion-exclusion over these points in increasing order, with binomial
coefficients modulo 1,000,000,007 from precomputed factorials; the
transition matrix between blocks of points is applied with NumPy.
"""
from array import array
from math import isqrt
import numpy as np

MOD = 1_000_000_007

def _factorials(limit):
    fact = array('I', [1]) * (limit + 1)
    f = 1
    for i in range(1, limit + 1):
        f = f * i % MOD
        fact[i] = f
    inv_fact = array('I', [1]) * (limit + 1)
    inv_fact[limit] = pow(fact[limit], MOD - 2, MOD)
    for i in range(limit, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    return (np.frombuffer(fact, dtype=np.uint32).astype(np.int64),
            np.frombuffer(inv_fact, dtype=np.uint32).astype(np.int64))

def solve(n=10 ** 7):
    # Inadmissible points.
    r = isqrt(n)
    squares = {i * i for i in range(1, isqrt(2 * n) + 1)}
    points = []
    for i in range(1, r + 1):
        ii = i * i
        for j in range(1, r + 1):
            if ii + j * j in squares:
                points.append((ii, j * j))
    points.sort()
    fact, inv_fact = _factorials(2 * n)
    def binom(a, b):
        # a, b are NumPy arrays with 0 <= b <= a (masked by caller).
        return fact[a] * inv_fact[b] % MOD * inv_fact[a - b] % MOD
    px = np.array([p[0] for p in points], dtype=np.int64)
    py = np.array([p[1] for p in points], dtype=np.int64)
    total_to_point = binom(px + py, px)
    ways = np.zeros(len(points), dtype=np.int64)
    block = 512
    for start in range(0, len(points), block):
        end = min(len(points), start + block)
        # Subtract contributions from earlier blocks.
        if start:
            dx = px[start:end, None] - px[None, :start]
            dy = py[start:end, None] - py[None, :start]
            valid = (dx >= 0) & (dy >= 0)
            trans = np.zeros(dx.shape, dtype=np.int64)
            trans[valid] = binom((dx + dy)[valid], dx[valid])
            contrib = trans @ ways[:start] % MOD
            ways[start:end] = (total_to_point[start:end] - contrib) % MOD
        else:
            ways[start:end] = total_to_point[start:end]
        # Within the block, process points sequentially (they are sorted
        # by x then y, so earlier points in the block can precede later
        # ones only when both coordinates are <=).
        for i in range(start, end):
            if i > start:
                dx = px[i] - px[start:i]
                dy = py[i] - py[start:i]
                valid = (dx >= 0) & (dy >= 0)
                if np.any(valid):
                    trans = binom((dx + dy)[valid], dx[valid])
                    ways[i] = (ways[i] - int(trans @ ways[start:i][valid] % MOD)) % MOD
    # Total paths minus those through an inadmissible point.
    answer = int(binom(np.array([2 * n]), np.array([n]))[0])
    if points:
        dx = n - px
        dy = n - py
        trans = binom(dx + dy, dx)
        answer = (answer - int(trans @ ways % MOD)) % MOD
    return answer

if __name__ == "__main__":
    print(solve())
