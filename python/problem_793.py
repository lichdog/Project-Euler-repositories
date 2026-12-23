"""Median of pairwise products of a pseudorandom sequence.

https://projecteuler.net/problem=793

Approach: generate and sort the sequence.  For a candidate value X, the
number of pairs i < j with S_i * S_j <= X is counted for all i at once
with a vectorised binary search (numpy searchsorted).  Binary searching X
for the point where this count reaches the median rank gives the median
product exactly.

Answer: 475808650131120
"""

import numpy as np

MOD = 50515093


def sequence(n: int) -> np.ndarray:
    s = np.empty(n, dtype=np.int64)
    x = 290797
    for i in range(n):
        s[i] = x
        x = (x * x) % MOD
    s.sort()
    return s


def count_pairs(a: np.ndarray, X: int) -> int:
    # for each i, j > i with a[j] <= X // a[i]
    limits = X // a
    idx = np.searchsorted(a, limits, side="right")
    counts = idx - np.arange(len(a), dtype=np.int64) - 1
    return int(counts[counts > 0].sum())


def M(n: int) -> int:
    a = sequence(n)
    total_pairs = n * (n - 1) // 2
    rank = (total_pairs + 1) // 2  # 1-indexed median rank
    lo = -1  # count_pairs(lo) < rank
    hi = int(a[-1]) * int(a[-2])  # count_pairs(hi) = total_pairs >= rank
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if count_pairs(a, mid) >= rank:
            hi = mid
        else:
            lo = mid
    return hi


def solve() -> int:
    ans = M(1000003)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
