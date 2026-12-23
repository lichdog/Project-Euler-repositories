"""Project Euler 816: shortest distance among two million pseudorandom points.
https://projecteuler.net/problem=816

Approach: sort the points by x.  Adjacent-in-x pairs give an initial
upper bound delta on the closest distance; any better pair must lie in
an x-window of width delta, which contains only a handful of points, so
enumerating the few possible shifts in the sorted order and checking
those pairs exactly (integer squared distances) finds the minimum.

Answer: 20.880613018
"""
import math

import numpy as np


def solve(k=2_000_000):
    s = np.empty(2 * k, dtype=np.int64)
    x = 290797
    for i in range(2 * k):
        s[i] = x
        x = x * x % 50515093
    pts = np.column_stack((s[0::2], s[1::2]))
    pts = pts[np.argsort(pts[:, 0])]
    dx = np.diff(pts[:, 0])
    dy = np.diff(pts[:, 1])
    best = int(np.min(dx * dx + dy * dy))
    delta = math.sqrt(best)
    xs = pts[:, 0]
    right = np.searchsorted(xs, xs + delta, side="left")
    maxshift = int(np.max(right - np.arange(k) - 1))
    for shift in range(1, maxshift + 1):
        dx = pts[shift:, 0] - pts[:-shift, 0]
        mask = dx * dx < best
        if not np.any(mask):
            continue
        dy = pts[shift:, 1] - pts[:-shift, 1]
        dist = dx[mask] * dx[mask] + dy[mask] * dy[mask]
        best = min(best, int(np.min(dist)))
    out = f"{math.sqrt(best):.9f}"
    print(out)
    return out


if __name__ == "__main__":
    solve()
