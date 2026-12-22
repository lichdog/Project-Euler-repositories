"""Problem 189: Count proper 3-colourings of a triangular grid of side 8.
Approach: Dynamic programming row by row keeping only the colours of the upward triangles, encoded in base 3; between two consecutive upward triangles of a row, the downward triangle between them and the upward triangle above leave 0, 1 or 2 choices depending on how many distinct colours are already present, and numpy evaluates the transition weights.
Answer: 10834893628237824
"""
import numpy as np

WEIGHT = np.zeros((3, 3, 3), dtype=np.int64)
for above in range(3):
    for left in range(3):
        for right in range(3):
            distinct = len({above, left, right})
            WEIGHT[above, left, right] = 0 if distinct == 3 else (2 if distinct == 1 else 1)

def digits(length):
    codes = np.arange(3 ** length)
    return [(codes // 3 ** (length - 1 - j)) % 3 for j in range(length)]

def solve():
    dp = np.ones(3, dtype=np.int64)
    for row in range(2, 9):
        up_digits = digits(row)
        prev_digits = digits(row - 1)
        ndp = np.zeros(3 ** row, dtype=np.int64)
        for code, count in enumerate(dp):
            if count == 0:
                continue
            weight = np.ones(3 ** row, dtype=np.int64)
            for j in range(row - 1):
                weight *= WEIGHT[prev_digits[j][code], up_digits[j], up_digits[j + 1]]
            ndp += count * weight
        dp = ndp
    return int(dp.sum())
if __name__ == "__main__":
    print(solve())
