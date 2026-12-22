"""Problem 353: Minimum-risk route between poles over integer sphere stations.
https://projecteuler.net/problem=353
Approach: Integer points on each sphere are generated in one octant and
expanded by symmetry.  A nearest-neighbour graph (64 neighbours, checked
against 32) with edge risk (angle/pi)^2 is searched with Dijkstra's
algorithm from the north pole to the south pole.
"""
import itertools
import math

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree


def _points(radius):
    octant = []
    r2 = radius * radius
    for x in range(radius + 1):
        ymax = min(x, math.isqrt(r2 - x * x))
        y = np.arange(ymax + 1, dtype=np.int64)
        rem = r2 - x * x - y * y
        z = np.sqrt(rem).astype(np.int64)
        z = np.where((z + 1) * (z + 1) <= rem, z + 1, z)
        z = np.where(z * z > rem, z - 1, z)
        mask = (z * z == rem) & (z <= y)
        if mask.any():
            yy, zz = y[mask], z[mask]
            octant.append(np.column_stack(
                [np.full(len(yy), x, dtype=np.int64), yy, zz]))
    octant = np.vstack(octant)
    expanded = []
    for perm in set(itertools.permutations(range(3))):
        base = octant[:, perm]
        for signs in itertools.product((1, -1), repeat=3):
            expanded.append(base * np.array(signs))
    return np.unique(np.vstack(expanded), axis=0)


def _minimum_risk(radius, neighbours=64):
    points = _points(radius).astype(float)
    count = len(points)
    k = min(neighbours + 1, count)
    dist, idx = cKDTree(points).query(points, k=k, workers=-1)
    rows = np.repeat(np.arange(count), k)
    cols = idx.ravel()
    chords = dist.ravel()
    mask = cols != rows
    rows, cols, chords = rows[mask], cols[mask], chords[mask]
    theta = 2.0 * np.arcsin(np.minimum(1.0, chords / (2.0 * radius)))
    weights = (theta / math.pi) ** 2
    graph = csr_matrix((weights, (rows, cols)), shape=(count, count))
    start = int(np.argmax(points[:, 2]))
    goal = int(np.argmin(points[:, 2]))
    return dijkstra(graph, indices=start)[goal]


def solve():
    total = sum(_minimum_risk(2 ** n - 1) for n in range(1, 16))
    return f"{total:.10f}"


if __name__ == "__main__":
    print(solve())
