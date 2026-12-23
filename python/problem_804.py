"""Project Euler 804: lattice points under a binary quadratic form.
https://projecteuler.net/problem=804

Approach: T(N) counts nonzero (x, y) with x^2 + xy + 41y^2 <= N.
Substituting u = 2x + y, v = y gives u^2 + 163v^2 <= 4N with u and v of
the same parity.  For each v the admissible u form a symmetric interval
whose size is read off from an integer square root; NumPy evaluates all
|v| <= sqrt(4N/163) in chunks, using symmetry in v.

Answer: 4921370551019052
"""
import math

import numpy as np


def solve(n=10**16):
    vmax = math.isqrt(4 * n // 163)
    total = 0
    chunk = 2_000_000
    for start in range(0, vmax + 1, chunk):
        v = np.arange(start, min(start + chunk, vmax + 1), dtype=np.int64)
        rem = 4 * n - 163 * v * v
        m = np.sqrt(rem.astype(np.float64)).astype(np.int64)
        for _ in range(3):
            m = np.where((m + 1) * (m + 1) <= rem, m + 1, m)
            m = np.where(m * m > rem, m - 1, m)
        cnt = np.where((m - v) % 2 == 0, m + 1, m)
        if start == 0:
            total += int(cnt[0]) + 2 * int(cnt[1:].sum())
        else:
            total += 2 * int(cnt.sum())
    ans = total - 1  # remove the origin
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
