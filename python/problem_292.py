"""Problem 292: Count convex lattice polygons with integer side lengths and perimeter at most 120, up to translation.
Approach: Edge directions split into an upper and a lower chain with equal vector sum; a dynamic program over primitive Pythagorean directions tabulates chain sums and lengths, and matching chains are paired.
Answer: 3600060866
"""
import numpy as np
from math import gcd, isqrt

def solve():
    n = 120
    dirs = []
    for length in range(1, n // 2 + 1):
        for a in range(-length, length + 1):
            b = isqrt(length * length - a * a)
            if b * b != length * length - a * a:
                continue
            if b == 0 and a < 0:
                continue
            if gcd(abs(a), b) == 1:
                dirs.append((a, b, length))
    r = n // 2
    dp = np.zeros((2 * r + 1, r + 1, n + 1), dtype=np.int64)
    dp[r, 0, 0] = 1
    for a, b, length in dirs:
        ndp = dp.copy()
        t = 1
        while t * length <= n:
            dx, dy, dl = t * a, t * b, t * length
            x0 = max(0, -dx)
            x1 = min(2 * r + 1, 2 * r + 1 - dx)
            y1 = r + 1 - dy
            if x1 > x0 and y1 > 0:
                ndp[x0 + dx:x1 + dx, dy:dy + y1, dl:] += dp[x0:x1, :y1, :n + 1 - dl]
            t += 1
        dp = ndp
    flat = dp.reshape(-1, n + 1)
    prefix = np.cumsum(flat, axis=1)
    total = int((flat * prefix[:, ::-1]).sum())
    total -= 1  # the empty pair of chains
    total -= sum(r // length for _a, _b, length in dirs)  # degenerate segments
    return total

if __name__ == "__main__":
    print(solve())
