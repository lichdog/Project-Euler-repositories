"""Problem 210: Count lattice points B with |x| + |y| <= 10^9 making triangle OBC obtuse, where C = (r/4, r/4) for r = 10^9.
Approach: Obtuseness at O, at C, and at B gives three disjoint regions: x + y < 0, x + y > r/2, and the open disc with diameter OC; the first two are counted in closed form, the disc by summing column heights with numpy, and the r - 1 collinear points on line OC are subtracted.
Answer: 1598174770174689458
"""
import numpy as np
from math import isqrt

def disc_count(m):
    # Points (a, b) with a^2 + b^2 < 2 m^2, summed over columns a.
    limit = 2 * m * m - 1
    a_max = isqrt(limit)
    total = 0
    for start in range(0, a_max + 1, 5000000):
        a = np.arange(start, min(start + 5000000, a_max + 1), dtype=np.int64)
        val = limit - a * a
        b = np.sqrt(val.astype(np.float64)).astype(np.int64)
        for _ in range(3):
            too_big = (b + 1) * (b + 1) <= val
            b[too_big] += 1
            too_small = b * b > val
            b[too_small] -= 1
        column = 2 * b + 1
        if start == 0:
            total += int(column[0]) + 2 * int(column[1:].sum())
        else:
            total += 2 * int(column.sum())
    return total

def solve():
    r = 10 ** 9
    # Region x + y < 0: half the diamond off the diagonal x + y = 0.
    region_o = (2 * r * (r + 1) + 1 - (r + 1)) // 2
    # Region x + y > r/2: for each u = x + y in (r/2, r], v = x - y ranges
    # over [-r, r] with the parity of u, giving r + 1 or r values.
    region_c = (r // 4) * (2 * r + 1)
    region_b = disc_count(r // 8)
    return region_o + region_c + region_b - (r - 1)
if __name__ == "__main__":
    print(solve())
