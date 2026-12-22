"""Problem 376: Number of nontransitive sets of three six-sided dice with faces up to 30.
https://projecteuler.net/problem=376
Approach: Count ordered triples (A,B,C) with A beating B, B beating C and
C beating A by sweeping face values upward.  The DP state records how many
faces of each die have been placed and the three win counts, capped at 19
(the threshold for beating) and pruned when a win count can no longer
reach 19.  One sweep step is a fixed sparse transition, applied 30 times.
Each unordered nontransitive set is counted three times.
"""
import numpy as np
from scipy import sparse

CAP = 19


def _lo(placed):
    # Minimum current win count that can still exceed 18: each unplaced
    # face of the winning die can beat at most six opposing faces.
    return max(0, 19 - 6 * (6 - placed))


def _states():
    states = []
    index = {}
    for a in range(7):
        for b in range(7):
            for c in range(7):
                lo1, lo2, lo3 = _lo(a), _lo(b), _lo(c)
                hi1, hi2, hi3 = min(CAP, a * b), min(CAP, b * c), min(CAP, c * a)
                if hi1 < lo1 or hi2 < lo2 or hi3 < lo3:
                    continue
                for w1 in range(lo1, hi1 + 1):
                    for w2 in range(lo2, hi2 + 1):
                        for w3 in range(lo3, hi3 + 1):
                            index[(a, b, c, w1, w2, w3)] = len(states)
                            states.append((a, b, c, w1, w2, w3))
    return states, index


def _count(n):
    states, index = _states()
    rows = []
    cols = []
    for col, (a, b, c, w1, w2, w3) in enumerate(states):
        for i in range(7 - a):
            na = a + i
            nw1_base = w1 + i * b
            for j in range(7 - b):
                nb = b + j
                nw1 = min(CAP, nw1_base)
                if nw1 < _lo(na):
                    continue
                nw2 = min(CAP, w2 + j * c)
                if nw2 < _lo(nb):
                    continue
                for k in range(7 - c):
                    nc = c + k
                    nw3 = min(CAP, w3 + k * a)
                    if nw3 < _lo(nc):
                        continue
                    rows.append(index[(na, nb, nc, nw1, nw2, nw3)])
                    cols.append(col)
    size = len(states)
    mat = sparse.csr_matrix(
        (np.ones(len(rows), dtype=np.int64), (rows, cols)), shape=(size, size)
    )
    vec = np.zeros(size, dtype=np.int64)
    vec[index[(0, 0, 0, 0, 0, 0)]] = 1
    for _ in range(n):
        vec = mat @ vec
    return int(vec[index[(6, 6, 6, CAP, CAP, CAP)]]) // 3


def solve():
    return _count(30)


if __name__ == "__main__":
    print(solve())
