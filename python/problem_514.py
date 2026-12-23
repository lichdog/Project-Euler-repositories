"""Problem 514: Expected convex hull area for random pins on a 101x101 geoboard.
https://projecteuler.net/problem=514
Approach: By the shoelace formula, sum over directed boundary edges u->v: such an edge occurs exactly when u and v are present, no pin lies between them, and no pin lies strictly to the right of the directed line.  Grouping displacements by primitive direction makes the probability depend only on the line through u, whose right-hand pin count comes from the distribution of cross products over the grid.
"""
import math

import numpy as np


def E(N):
    p = 1 / (N + 1)
    q = 1 - p
    xs, ys = np.meshgrid(np.arange(N + 1), np.arange(N + 1))
    x = xs.ravel().astype(np.int64)
    y = ys.ravel().astype(np.int64)
    # W[k] = sum_{j=1}^k j q^(j-1), for displacements j times a primitive step.
    W = np.zeros(N + 2)
    for k in range(1, N + 2):
        W[k] = W[k - 1] + k * q ** (k - 1)
    q_power = q ** np.arange((N + 1) ** 2 + 1)
    cache_x, cache_y = {}, {}

    def steps_x(dx):
        if dx not in cache_x:
            if dx > 0:
                cache_x[dx] = (N - x) // dx
            elif dx < 0:
                cache_x[dx] = x // (-dx)
            else:
                cache_x[dx] = np.full_like(x, N + 1)
        return cache_x[dx]

    def steps_y(dy):
        if dy not in cache_y:
            if dy > 0:
                cache_y[dy] = (N - y) // dy
            elif dy < 0:
                cache_y[dy] = y // (-dy)
            else:
                cache_y[dy] = np.full_like(y, N + 1)
        return cache_y[dy]

    total = 0.0
    for dx in range(-N, N + 1):
        for dy in range(-N, N + 1):
            if (dx == 0 and dy == 0) or math.gcd(abs(dx), abs(dy)) != 1:
                continue
            # t = cross(direction, u); cross(u, direction) = -t, and a grid
            # point w lies strictly right of the line iff cross(direction, w) < t.
            t = dx * y - dy * x
            t_min = int(t.min())
            hist = np.bincount(t - t_min)
            cumulative = np.empty(len(hist) + 1, dtype=np.int64)
            cumulative[0] = 0
            np.cumsum(hist, out=cumulative[1:])
            right = cumulative[t - t_min]
            steps = np.minimum(steps_x(dx), steps_y(dy))
            total += np.sum((-t) * q_power[right] * W[steps])
    return 0.5 * p * p * total


def solve(N=100):
    return f"{E(N):.5f}"


if __name__ == "__main__":
    print(solve())
