"""Problem 149: Find the greatest sum of a contiguous subsequence in any row, column or diagonal of the generated 2000 by 2000 table.
Approach: Generate the lagged-Fibonacci entries, then use prefix sums minus their running minimum along rows, columns and both diagonal directions (zero-padded).
Answer: 52852124
"""
import numpy as np
def best_along(matrix, axis):
    shape = list(matrix.shape)
    shape[axis] += 1
    prefix = np.zeros(shape, dtype=np.int64)
    if axis == 0:
        np.cumsum(matrix, axis=0, out=prefix[1:, :])
    else:
        np.cumsum(matrix, axis=1, out=prefix[:, 1:])
    return int((prefix - np.minimum.accumulate(prefix, axis=axis)).max())
def solve():
    size = 2000
    entries = [0] * (size * size)
    for k in range(55):
        term = k + 1
        entries[k] = (100003 - 200003 * term + 300007 * term ** 3) % 1000000 - 500000
    for k in range(55, size * size):
        combined = entries[k - 24] + entries[k - 55]
        entries[k] = combined - 500000 if combined >= 0 else combined + 500000
    table = np.array(entries, dtype=np.int64).reshape(size, size)
    best = max(best_along(table, 0), best_along(table, 1))
    diagonals = np.zeros((size, 2 * size - 1), dtype=np.int64)
    for row in range(size):
        diagonals[row, row:row + size] = table[row]
    best = max(best, best_along(diagonals, 0))
    diagonals[:] = 0
    for row in range(size):
        start = size - 1 - row
        diagonals[row, start:start + size] = table[row]
    return max(best, best_along(diagonals, 0))
if __name__ == "__main__":
    print(solve())
