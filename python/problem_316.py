"""Problem 316: Sum of expected first-occurrence positions g(floor(10^16/n)) for n = 2..999999 in a random digit sequence. https://projecteuler.net/problem=316
Approach: For a pattern, the expected completion time is the sum of 10^i over its border lengths i, so g is that sum minus the pattern length plus one.  Only border counts over all the values floor(10^16/n) are needed, and those are counted for each border length at once with NumPy digit arrays.
Answer: 542934735751917735
"""
import numpy as np

def _sum_g(numerator, n_max):
    n = np.arange(2, n_max + 1, dtype=np.int64)
    values = numerator // n
    # Decimal digits, most significant first, in a fixed-width array.
    width = len(str(int(values.max())))
    digits = np.empty((len(values), width), dtype=np.int64)
    x = values.copy()
    for pos in range(width - 1, -1, -1):
        digits[:, pos] = x % 10
        x //= 10
    lengths = np.ones(len(values), dtype=np.int64)
    threshold = 10
    while threshold <= int(values.max()):
        lengths += values >= threshold
        threshold *= 10
    total = 0
    # Full-length border contribution and the -length+1 term.
    for length in range(1, width + 1):
        count = int(np.count_nonzero(lengths == length))
        total += count * (10 ** length - length + 1)
    # Proper borders: first i digits of the value equal its last i digits.
    # In the fixed-width array the value starts at column width-length.
    for i in range(1, width):
        mask = lengths > i
        if not np.any(mask):
            continue
        # Compare digit by digit; rows have varying start columns, so
        # gather the relevant columns for each offset j.
        rows = np.flatnonzero(mask)
        start = width - lengths[rows]
        ok = np.ones(len(rows), dtype=bool)
        for j in range(i):
            ok &= digits[rows, start + j] == digits[rows, width - i + j]
            if not np.any(ok):
                break
        total += int(np.count_nonzero(ok)) * 10 ** i
    return total

def solve():
    return _sum_g(10 ** 16, 999999)

if __name__ == "__main__":
    print(solve())
