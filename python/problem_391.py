"""Problem 391: Sum of M(n)^3 for n = 1..1000 in the hopping game on
the set S of cumulative binary digit sums.
https://projecteuler.net/problem=391
Approach: Losing positions are generated backwards from the terminal
position by repeatedly replacing X with prev_S(X - n - 1); the last
value <= n is M(n).  Generalise to blocks: for v_t(k) = s_k + t k and
the block k in [0, 2^m), let G_{t,m}(delta) be the threshold left
after processing the block backwards starting from v_t(2^m) + delta.
Splitting the block in half (the upper half has t increased by 1)
gives G_{t,m}(d) = G_{t,m-1}(G_{t+1,m-1}(d - 1)), with base
G_{t,0}(d) = -n - 1 if 1 + t + d >= 0 else 1 + t + d, and
M(n) = G_{0,n+1}(-n - 2) + n + 1.  The functions are tabulated over
a range of delta with NumPy.  Once G_{0,m} is constant on
[-n - 2, -1] it stays constant for every larger m (the inner call
always lands back in that interval), so the tabulation can stop
long before m reaches n + 1; this happens by m = 25 for n <= 1000.
"""
from functools import lru_cache

import numpy as np


def _m_dp(n, m_max=32):
    """M(n) by tabulating G_{t,m} over delta, or None if the
    constancy stopping criterion is not met within m_max layers."""
    d_min = -n - 5 - m_max
    deltas = np.arange(d_min, 0)
    width = len(deltas)
    rows = m_max + 2
    prev = np.empty((rows, width), dtype=np.int32)
    for t in range(rows):
        prev[t] = np.where(deltas >= -1 - t, -n - 1, 1 + t + deltas)
    rel_start = -n - 2 - d_min
    for m in range(1, m_max + 1):
        active = rows - m
        inner = np.empty((active - 1, width), dtype=np.int32)
        inner[:, 1:] = prev[1:active, :-1]
        inner[:, 0] = d_min
        idx = np.clip(inner - d_min, 0, width - 1)
        cur = np.empty((active, width), dtype=np.int32)
        cur[:-1] = np.take_along_axis(prev[:active - 1], idx, axis=1)
        cur[-1] = prev[active - 1]
        prev = cur
        vals = prev[0, rel_start:]
        if np.all(vals == vals[0]):
            return int(vals[0]) + n + 1
    return None


def _m_exact(n):
    @lru_cache(maxsize=None)
    def g(t, m, delta):
        if m == 0:
            return -n - 1 if 1 + t + delta >= 0 else 1 + t + delta
        return g(t, m - 1, g(t + 1, m - 1, delta - 1))

    return g(0, n + 1, -n - 2) + n + 1


def solve():
    total = 0
    for n in range(1, 1001):
        value = _m_dp(n)
        if value is None:
            value = _m_exact(n)
        total += value ** 3
    return total


if __name__ == "__main__":
    print(solve())
