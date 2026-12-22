"""Problem 279: Count integer-sided triangles of perimeter at most 10^8 having an angle that is a whole number of degrees.
Approach: By Niven's theorem such an angle is 60, 90 or 120 degrees; primitive parametrizations for the 90 and 120 degree cases, plus two constructions giving the non-equilateral 60 degree cases, are summed over multiples with NumPy.
Answer: 416577688
"""
import math
import numpy as np

def solve():
    n = 10 ** 8
    total = n // 3  # equilateral triangles
    m = 2
    while 2 * m * (m + 1) <= n:  # right triangles, primitive perimeter 2m(m+k)
        kmax = min(m - 1, n // (2 * m) - m)
        start = 1 if m % 2 == 0 else 2
        if start <= kmax:
            k = np.arange(start, kmax + 1, 2, dtype=np.int64)
            k = k[np.gcd(m, k) == 1]
            total += int((n // (2 * m * (m + k))).sum())
        m += 1
    m = 2
    while (m + 1) * (2 * m + 1) <= n or 3 * m * (m + 1) <= n:
        kmax = int((-3 * m + math.isqrt(m * m + 4 * n)) // 2)
        kmax = max(kmax, n // (3 * m) - m)
        kmax = min(m - 1, kmax)
        if kmax >= 1:
            k = np.arange(1, kmax + 1, dtype=np.int64)
            k = k[(np.gcd(m, k) == 1) & ((m - k) % 3 != 0)]
            # 120 degree primitive perimeter (m+k)(2m+k); the two
            # associated 60 degree families have perimeters
            # 3m(m+k) and (2m+k)(m+2k).
            total += int((n // ((m + k) * (2 * m + k))).sum())
            total += int((n // (3 * m * (m + k))).sum())
            total += int((n // ((2 * m + k) * (m + 2 * k))).sum())
        m += 1
    return total

if __name__ == "__main__":
    print(solve())
