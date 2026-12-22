"""Problem 332: Sum over radii of the smallest spherical triangle area with integer-coordinate vertices.
https://projecteuler.net/problem=332
Approach: Enumerate integer points on each sphere and minimise tan^2(excess/2) over triples using the Gram determinant formula, vectorised with NumPy.
"""
import math
import numpy as np


def smallest_area(r):
    points = []
    for x in range(-r, r + 1):
        for y in range(-r, r + 1):
            rem = r * r - x * x - y * y
            if rem < 0:
                continue
            z = math.isqrt(rem)
            if z * z == rem:
                points.append((x, y, z))
                if z:
                    points.append((x, y, -z))
    unit = np.array(points, dtype=np.float64) / r
    dots = unit @ unit.T
    best = np.inf
    for i in range(len(unit) - 2):
        sub = dots[i + 1:, i + 1:]
        y = dots[i, i + 1:][:, None]
        z = dots[i, i + 1:][None, :]
        det = 1 + 2 * sub * y * z - sub * sub - y * y - z * z
        den = 1 + sub + y + z
        with np.errstate(divide="ignore", invalid="ignore"):
            score = np.where(det > 1e-12, det / (den * den), np.inf)
        best = min(best, float(np.min(score)))
    return r * r * 2 * math.atan(math.sqrt(best))


def solve():
    return f"{sum(smallest_area(r) for r in range(1, 51)):.6f}"


if __name__ == "__main__":
    print(solve())
