"""Problem 195: Count integer-sided triangles with exactly one 60-degree angle and incircle radius at most 1053779.
Approach: Primitive triangles are parametrised by coprime p<q with inradius sqrt(3)*p*q/2, or a third of that when q is congruent to p modulo 3; each primitive shape contributes a floor count of scalings. Sum over p with numpy vectorisation over q.
Answer: 75085391
"""
import numpy as np
from math import isqrt

def solve():
    bound = 1053779
    limit_plain = isqrt(4 * bound * bound // 3)
    limit_third = isqrt(12 * bound * bound)
    total = 0
    p = 1
    while p * (p + 1) <= limit_third:
        q = np.arange(p + 1, limit_third // p + 1, dtype=np.int64)
        t = p * q
        values = np.where((q - p) % 3 == 0, limit_third // t, limit_plain // t)
        total += int(values[np.gcd(p, q) == 1].sum())
        p += 1
    return total
if __name__ == "__main__":
    print(solve())
