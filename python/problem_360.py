"""Problem 360: Sum of Manhattan distances of integer points on a huge sphere.
https://projecteuler.net/problem=360
Approach: The factor 2^10 only scales the points.  For radius 5^b, points at
the next level are the scaled old points plus the non-divisible images under
six explicit maps multiplying a coordinate pair by 3+4i or 3-4i and scaling
the remaining coordinate by 5; these are generated in NumPy blocks.
"""
import numpy as np


def _children(pts):
    x, y, z = pts[:, 0], pts[:, 1], pts[:, 2]
    return [
        np.column_stack([5 * x, 3 * y - 4 * z, 4 * y + 3 * z]),
        np.column_stack([5 * x, 3 * y + 4 * z, -4 * y + 3 * z]),
        np.column_stack([3 * x - 4 * z, 5 * y, 4 * x + 3 * z]),
        np.column_stack([3 * x + 4 * z, 5 * y, -4 * x + 3 * z]),
        np.column_stack([3 * x - 4 * y, 4 * x + 3 * y, 5 * z]),
        np.column_stack([3 * x + 4 * y, -4 * x + 3 * y, 5 * z]),
    ]


def _sum_radius_5_pow(b):
    pts = np.array(
        [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]],
        dtype=np.int32,
    )
    for level in range(b):
        last = level == b - 1
        total = 5 * int(np.abs(pts.astype(np.int64)).sum()) if last else 0
        blocks = [] if not last else None
        chunk = 1_000_000
        for start in range(0, len(pts), chunk):
            for child in _children(pts[start:start + chunk]):
                keep = np.any(child % 5 != 0, axis=1)
                child = child[keep]
                if last:
                    total += int(np.abs(child.astype(np.int64)).sum())
                else:
                    blocks.append(child)
        if last:
            return total
        pts = np.vstack([5 * pts] + blocks)
    return int(np.abs(pts.astype(np.int64)).sum())


def solve():
    # Radius 10^10 = 2^10 * 5^10; the power of two scales every point.
    return (2 ** 10) * _sum_radius_5_pow(10)


if __name__ == "__main__":
    print(solve())
