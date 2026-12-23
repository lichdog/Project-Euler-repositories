"""Problem 630: Crossed lines through 2500 generated points.
https://projecteuler.net/problem=630
Approach: Every pair of points determines a line; normalise its equation
(A, B, C) with A x + B y = C by the gcd and a sign convention and deduplicate
with numpy.  A line is crossed by every other line except those parallel to
it, so S is the sum over lines of (number of lines - size of its parallel
class).
"""
import numpy as np


def points(n):
    s = 290797
    coords = []
    for _ in range(2 * n):
        s = (s * s) % 50515093
        coords.append((s % 2000) - 1000)
    xs = np.array(coords[0::2], dtype=np.int64)
    ys = np.array(coords[1::2], dtype=np.int64)
    return xs, ys


def solve_n(n):
    xs, ys = points(n)
    a_list, b_list, c_list = [], [], []
    for i in range(n - 1):
        x1, y1 = xs[i], ys[i]
        x2, y2 = xs[i + 1 :], ys[i + 1 :]
        A = y2 - y1
        B = x1 - x2
        C = A * x1 + B * y1
        g = np.gcd(np.gcd(A, B), C)
        A, B, C = A // g, B // g, C // g
        flip = (A < 0) | ((A == 0) & (B < 0))
        A = np.where(flip, -A, A)
        B = np.where(flip, -B, B)
        C = np.where(flip, -C, C)
        a_list.append(A)
        b_list.append(B)
        c_list.append(C)
    A = np.concatenate(a_list)
    B = np.concatenate(b_list)
    C = np.concatenate(c_list)
    lines = np.unique(np.stack([A, B, C], axis=1), axis=0)
    m = len(lines)
    _, parallel_counts = np.unique(lines[:, :2], axis=0, return_counts=True)
    # Sum over lines of (m - parallel class size)
    #   = m^2 - sum over classes of (class size)^2.
    return int(m * m - int((parallel_counts.astype(np.int64) ** 2).sum()))


def solve():
    return solve_n(2500)


if __name__ == "__main__":
    print(solve())
