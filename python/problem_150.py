"""Problem 150: Find the smallest sub-triangle sum in the generated 1000-row triangular array.
Approach: Generate entries with the linear congruential generator, pad rows with a huge value, and grow every sub-triangle one row at a time using row prefix sums in NumPy.
Answer: -271248680
"""
import numpy as np
def solve():
    rows = 1000
    values = []
    state = 0
    for _ in range(rows * (rows + 1) // 2):
        state = (615949 * state + 797807) % (1 << 20)
        values.append(state - (1 << 19))
    table = np.full((rows, rows), 10 ** 12, dtype=np.int64)
    position = 0
    for row in range(rows):
        table[row, :row + 1] = values[position:position + row + 1]
        position += row + 1
    prefix = np.zeros((rows, rows + 1), dtype=np.int64)
    np.cumsum(table, axis=1, out=prefix[:, 1:])
    sums = np.zeros((rows, rows), dtype=np.int64)
    buffer = np.empty((rows, rows), dtype=np.int64)
    best = 10 ** 18
    for height in range(1, rows + 1):
        size = rows + 1 - height
        np.subtract(prefix[height - 1:, height:rows + 1], prefix[height - 1:, :size],
                    out=buffer[:size, :size])
        current = sums[:size, :size]
        current += buffer[:size, :size]
        best = min(best, int(current.min()))
    return best
if __name__ == "__main__":
    print(solve())
