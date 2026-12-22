"""Problem 299: Count triplets below 10^8 for which three constructed triangles are similar.
Approach: Similarity forces one of two families, an incentre family built from Pythagorean triples and an isosceles family; both are counted by summing floor divisions over primitive parametrizations with NumPy.
Answer: 549936643
"""
import math
import numpy as np

def solve():
    limit = 10 ** 8 - 1
    total = 0
    m = 2
    while m * m + 2 * m - 1 <= limit:
        tmin = 1
        if 2 * m * m > limit:
            tmin = math.isqrt(2 * m * m - limit)
            while tmin * tmin < 2 * m * m - limit:
                tmin += 1
        t_start = tmin if tmin % 2 == 1 else tmin + 1
        if t_start < m:
            t = np.arange(t_start, m, 2, dtype=np.int64)
            t = t[np.gcd(m, m - t) == 1]
            total += 2 * int((limit // (2 * m * m - t * t)).sum())
        m += 1
    half = limit // 2
    z = 2
    while z * z + 1 <= half:
        xmax = min(z - 1, math.isqrt(half - z * z))
        start = 1 if z % 2 == 0 else 2
        if start <= xmax:
            x = np.arange(start, xmax + 1, 2, dtype=np.int64)
            x = x[np.gcd(x, z) == 1]
            total += int((half // (x * x + z * z)).sum())
        z += 1
    return total

if __name__ == "__main__":
    print(solve())
