"""Problem 414: Kaprekar routine for five digits in bases 6k+3, k=2..300.
https://projecteuler.net/problem=414
Approach: One Kaprekar step depends only on A=max-min and
B=second-max-second-min of the sorted digits, and the constant corresponds
to (A,B)=(2b/3,b/3).  Digit strings are counted by (A,B) in closed form,
distances to the fixed state in the (A,B) functional graph are found for
all states at once by binary lifting with NumPy, and bases are split over
worker processes.  The answer is the last 18 digits of the total.
"""
import os
from multiprocessing import Pool
import numpy as np

def _S_base(b):
    # States (A,B), 0<=B<=A<b, indexed by A(A+1)//2+B.
    A = np.repeat(np.arange(b, dtype=np.int32),
                  np.arange(1, b + 1, dtype=np.int32))
    n_states = A.size
    idx = np.arange(n_states, dtype=np.int32)
    B = (idx - A * (A + 1) // 2).astype(np.int32)
    # Digits after one Kaprekar step, sorted.
    digs = np.empty((5, n_states), dtype=np.int32)
    digs[0] = np.where(B > 0, A, A - 1)
    digs[1] = np.where(B > 0, B - 1, b - 1)
    digs[2] = b - 1
    digs[3] = np.where(B > 0, b - 1 - B, b - 1)
    digs[4] = b - A
    digs.sort(axis=0)
    Ap = digs[4] - digs[0]
    Bp = digs[3] - digs[1]
    del digs
    nxt = (Ap * (Ap + 1) // 2 + Bp).astype(np.int32)
    fixed = (2 * b // 3) * (2 * b // 3 + 1) // 2 + b // 3
    nxt[fixed] = fixed
    nxt[0] = 0
    # Binary lifting: distance from each state to the fixed state.
    K = max(1, b.bit_length() + 1)
    ups = [nxt]
    for _ in range(K):
        ups.append(ups[-1][ups[-1]])
    cur = np.arange(n_states, dtype=np.int32)
    dist = np.zeros(n_states, dtype=np.int32)
    for k in range(K, -1, -1):
        anc = ups[k][cur]
        mask = anc != fixed
        cur[mask] = anc[mask]
        dist[mask] += 1 << k
    dist[cur != fixed] += 1
    # Count of digit strings with given (A,B): with x=b-A, y=A-B, z=B,
    # the count is x*F(y,z) for the piecewise F below (from gap patterns
    # of the sorted digits and their permutations).
    y = (A - B).astype(np.int64)
    z = B.astype(np.int64)
    x = (b - A).astype(np.int64)
    F = 120 * y * z - 20
    F = np.where((y == 0) & (z > 0), 30 * z - 10, F)
    F = np.where((z == 0) & (y > 0), 20 * y - 10, F)
    F = np.where((y == 0) & (z == 0), 1, F)
    count = x * F
    # sb = dist+1 for A>0, except the constant itself (counted once in
    # the A,B sum with value 1, but sb(constant)=0): subtract 1.
    total = int(np.sum(count[1:] * (dist[1:].astype(np.int64) + 1),
                       dtype=np.int64)) - 1
    return total

def _sum_bases(bases):
    return sum(_S_base(b) for b in bases)

def solve():
    bases = [6 * k + 3 for k in range(2, 301)]
    workers = min(4, os.cpu_count() or 1)
    if workers == 1:
        total = _sum_bases(bases)
    else:
        # Largest bases first, distributed round-robin for load balance.
        chunks = [[] for _ in range(workers * 10)]
        for i, b in enumerate(sorted(bases, reverse=True)):
            chunks[i % len(chunks)].append(b)
        with Pool(workers) as pool:
            total = sum(pool.map(_sum_bases, chunks))
    return f"{total % 10 ** 18:018d}"

if __name__ == "__main__":
    print(solve())
