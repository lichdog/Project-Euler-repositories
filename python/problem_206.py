"""Problem 206: Find the integer whose square has the digit pattern 1_2_3_4_5_6_7_8_9_0.
Approach: The root is a multiple of 10 ending in 30 or 70; scan those candidates in the square-root range with numpy and test the fixed digits of the square.
Answer: 1389019170
"""
import numpy as np
from math import isqrt

def solve():
    lo = isqrt(1020304050607080900)
    hi = isqrt(1929394959697989990)
    fixed = [(16, 9), (14, 8), (12, 7), (10, 6), (8, 5), (6, 4), (4, 3), (2, 2)]
    for start in range(lo // 100 * 100, hi + 1, 10000000):
        cand = np.concatenate([
            np.arange(start + 30, min(start + 10000000, hi + 1), 100, dtype=np.int64),
            np.arange(start + 70, min(start + 10000000, hi + 1), 100, dtype=np.int64),
        ])
        cand = cand[(cand >= lo) & (cand <= hi)]
        square = cand * cand
        ok = np.ones(len(cand), dtype=bool)
        for pos, digit in fixed:
            ok &= (square // 10 ** (18 - pos)) % 10 == digit
        if ok.any():
            return int(cand[ok][0])
if __name__ == "__main__":
    print(solve())
