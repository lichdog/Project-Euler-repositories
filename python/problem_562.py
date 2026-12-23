"""Problem 562: Circumradius ratio for the largest-perimeter empty lattice triangle in a circle.
https://projecteuler.net/problem=562
Approach: An empty lattice triangle has area 1/2, so maximising the perimeter first maximises its longest side; writing that side's squared length as 4r^2-s, the endpoints are near-antipodal boundary points with a small sum vector, and searching those boundary points by increasing s finds the optimum.
"""
import math
from decimal import Decimal, getcontext

import numpy as np


def bezout(u, v):
    """Return (alpha, beta) with alpha*u + beta*v = 1 for coprime u, v."""
    if v == 0:
        return (1 if u > 0 else -1, 0)
    alpha = pow(u % abs(v), -1, abs(v))
    beta = (1 - alpha * u) // v
    return alpha, beta


def search(r, s_max):
    """All optimal-side candidates with s <= s_max, as (s, b^2, c^2)."""
    # One endpoint A of the longest side, moved by the dihedral symmetry
    # of the square into the octant x >= y >= 0.  Its squared-distance
    # deficit e = r^2 - |A|^2 is at most s/2.
    limit = s_max // 2
    x_min = int(math.sqrt(max(0, (r * r - limit) / 2)))
    candidates_a = []
    chunk = 1_000_000
    for start in range(x_min, r + 1, chunk):
        x = np.arange(start, min(r, start + chunk - 1) + 1, dtype=np.int64)
        rem = r * r - x * x
        y = np.sqrt(rem.astype(np.float64)).astype(np.int64)
        while True:
            too_low = (y + 1) * (y + 1) <= rem
            if not too_low.any():
                break
            y[too_low] += 1
        while True:
            too_high = y * y > rem
            if not too_high.any():
                break
            y[too_high] -= 1
        e = rem - y * y
        mask = e <= limit
        for xi, yi, ei in zip(x[mask].tolist(), y[mask].tolist(), e[mask].tolist()):
            yy, ee = yi, ei
            while yy >= 0 and ee <= limit:
                if yy <= xi:
                    candidates_a.append((xi, yy, ee))
                ee += 2 * yy - 1
                yy -= 1
    # The other endpoint is B = delta - A, where delta = A + B satisfies
    # |delta|^2 <= s.  Enumerate all such delta once.
    radius = math.isqrt(s_max)
    deltas = [
        (i, j, i * i + j * j)
        for i in range(-radius, radius + 1)
        for j in range(-radius, radius + 1)
        if 0 < i * i + j * j <= s_max
    ]
    di = np.array([d[0] for d in deltas], dtype=np.int64)
    dj = np.array([d[1] for d in deltas], dtype=np.int64)
    d2 = np.array([d[2] for d in deltas], dtype=np.int64)
    solutions = []
    for ax, ay, e_a in candidates_a:
        h = di * ax + dj * ay
        s_values = 4 * e_a + 4 * h - d2
        e_b = e_a + 2 * h - d2
        mask = (s_values > 0) & (s_values <= s_max) & (e_b >= 0)
        for index in np.nonzero(mask)[0].tolist():
            i, j, _ = deltas[index]
            s = int(s_values[index])
            bx, by = i - ax, j - ay
            if bx * bx + by * by > r * r:
                continue
            ux, uy = bx - ax, by - ay
            if math.gcd(ux, uy) != 1:
                continue
            # Third vertex C with det(u, C-A) = +/-1, inside the circle.
            alpha, beta = bezout(ux, uy)
            side2 = ux * ux + uy * uy
            for eps in (1, -1):
                cx0 = ax - beta * eps
                cy0 = ay + alpha * eps
                t0 = round(-(cx0 * ux + cy0 * uy) / side2)
                for t in range(t0 - 2, t0 + 3):
                    cx, cy = cx0 + t * ux, cy0 + t * uy
                    if cx * cx + cy * cy > r * r:
                        continue
                    if abs(ux * (cy - ay) - uy * (cx - ax)) != 1:
                        continue
                    b2 = (cx - ax) ** 2 + (cy - ay) ** 2
                    c2 = (cx - bx) ** 2 + (cy - by) ** 2
                    solutions.append((s, b2, c2))
    return solutions


def solve(r=10_000_000):
    s_max = 200
    while True:
        solutions = search(r, s_max)
        if solutions:
            break
        s_max *= 2
    s_min = min(s for s, _, _ in solutions)
    best = [sol for sol in solutions if sol[0] == s_min]
    # Among triangles with the same longest side, maximise the perimeter,
    # i.e. maximise sqrt(b^2) + sqrt(c^2).
    getcontext().prec = 60
    _, b2, c2 = max(
        best, key=lambda sol: Decimal(sol[1]).sqrt() + Decimal(sol[2]).sqrt()
    )
    # T = sqrt((4r^2-s) b^2 c^2) / (2r), rounded to the nearest integer.
    value = (4 * r * r - s_min) * b2 * c2
    k = math.isqrt(value) // (2 * r)
    while value >= r * r * (2 * k + 1) ** 2:
        k += 1
    while k > 0 and value < r * r * (2 * k - 1) ** 2:
        k -= 1
    return k


if __name__ == "__main__":
    print(solve())
