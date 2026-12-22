"""Problem 390: Sum of integral areas at most 10^10 of triangles with sides sqrt(1+b^2), sqrt(1+c^2), sqrt(b^2+c^2).
https://projecteuler.net/problem=390
Approach: Heron's formula gives area A with 4A^2 = b^2 c^2 + b^2 + c^2, so
b and c are even; writing b=2x, c=2y gives A^2 = 4x^2 y^2 + x^2 + y^2.
Put u = A - 2xy > 0; then x^2 + y^2 - u^2 = 4uxy.  For fixed u the
solutions (x,y) form chains under (x,y) -> (y, 4uy - x), each with a
unique minimal element satisfying y >= 4ux.  Writing y = 4ux + t for a
minimal element gives u = 2xt + sqrt((4x^2+1)t^2 + x^2).  The possible t
are solutions of the Pell-type equation w^2 - (4x^2+1)t^2 = x^2; each
class under multiplication by the unit (8x^2+1) + 4x*sqrt(4x^2+1) has a
representative with t <= 4x^2, so seeds are scanned in that range (or t
is scanned directly when the area bound is smaller) and generated upward.
"""
import math

import numpy as np


def _is_seed(x, t, w):
    """Whether w + t*sqrt(4x^2+1) lies in [x, x*unit), unit as above."""
    d = 4 * x * x + 1
    a = w - x * (8 * x * x + 1)
    b = 4 * x * x - t
    # Need a < b*sqrt(d), with b >= 0 for t <= 4x^2.
    if b == 0:
        return a < 0
    if a < 0:
        return True
    return a * a < b * b * d


def _t_values(x, t_max):
    """All t <= t_max with (4x^2+1)t^2 + x^2 a perfect square."""
    d = 4 * x * x + 1
    if 4 * x * x >= t_max:
        # Direct scan over the whole allowed range.
        t = np.arange(t_max + 1, dtype=np.int64)
        val = d * t * t + x * x
        w = np.sqrt(val.astype(np.float64)).astype(np.int64)
        good = (w * w == val) | ((w + 1) * (w + 1) == val)
        return t[good].tolist()
    values = []
    for t in range(4 * x * x + 1):
        w = math.isqrt(d * t * t + x * x)
        if w * w != d * t * t + x * x or not _is_seed(x, t, w):
            continue
        # Generate this Pell class upward by multiplying w + t*sqrt(d)
        # by (8x^2+1) + 4x*sqrt(d).
        while t <= t_max:
            values.append(t)
            w, t = w * (8 * x * x + 1) + t * d * 4 * x, w * 4 * x + t * (8 * x * x + 1)
    return values


def _sum_areas(limit):
    total = 0
    x = 1
    while 8 * x ** 3 + x <= limit:
        # Minimal element (x, y) has u >= x, y >= 4ux, hence
        # A = 2xy + u >= 8x^3 + x.  Also u > 4xt and A > 32x^3 t
        # for t >= 1, bounding t.
        t_max = limit // (32 * x ** 3) + 1
        for t in _t_values(x, t_max):
            w = math.isqrt((4 * x * x + 1) * t * t + x * x)
            u = 2 * x * t + w
            y = 4 * u * x + t
            if y <= x:
                continue
            # Follow the chain (x, y) -> (y, 4uy - x) with fixed u.
            cx, cy = x, y
            while True:
                area = 2 * cx * cy + u
                if area > limit:
                    break
                total += area
                cx, cy = cy, 4 * u * cy - cx
        x += 1
    return total


def solve():
    return _sum_areas(10 ** 10)


if __name__ == "__main__":
    print(solve())
