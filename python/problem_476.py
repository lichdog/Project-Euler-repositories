"""Problem 476: Average, over many integer triangles, of the maximum area covered by three non-overlapping circles inside the triangle.
https://projecteuler.net/problem=476
Approach: The optimal packing is the incircle plus corner-gap circles; with q_A, q_B the corner-gap radius ratios at the two smallest angles the area is pi*r^2*(1+q_A^2+max(q_B^2,q_A^4)), summed over all triangles with NumPy.
"""
import numpy as np


def S(n):
    total = 0.0
    count = 0
    for a in range(1, n // 2 + 1):
        b = np.arange(a, n - a + 1, dtype=float)[:, None]
        d = np.arange(a, dtype=float)[None, :]
        v = (a + d) / 2.0
        w = (a - d) / 2.0
        u = b - w
        c = b + d
        r2 = u * v * w / (b + v)
        t_a = np.sqrt(v * w / (b * c))
        t_b = np.sqrt(u * w / (a * c))
        q_a = (1.0 - t_a) / (1.0 + t_a)
        q_b = (1.0 - t_b) / (1.0 + t_b)
        area = np.pi * r2 * (1.0 + q_a**2 + np.maximum(q_b**2, q_a**4))
        total += float(area.sum())
        count += area.size
    return total / count


def solve():
    return f"{S(1803):.5f}"


if __name__ == "__main__":
    print(solve())
