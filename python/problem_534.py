"""Problem 534: Sum over weakness factors w of the number of ways to place 14 weak queens on a 14x14 board.
https://projecteuler.net/problem=534
Approach: One queen per row; dynamic programming over rows with state the last w columns (base-14 encoded, identified under left-right reflection), forbidding columns threatened vertically or diagonally within distance w.  Transitions are generated and aggregated with NumPy.
"""
import numpy as np


def Q(n, w):
    if w == 0:
        return n**n
    dtype = np.int32 if n**w < 2**31 else np.int64
    codes = np.array([0], dtype=dtype)
    counts = np.array([1], dtype=np.int64)
    for row in range(n):
        length = min(w, row)
        mask = np.zeros(codes.size, dtype=np.int32)
        if length:
            tmp = codes.copy()
            for d in range(1, length + 1):
                c = (tmp % n).astype(np.int32)
                tmp //= n
                mask |= np.left_shift(np.int32(1), c)
                mask |= np.left_shift(np.int32(1), np.maximum(c - d, 0)) * (c >= d)
                mask |= np.left_shift(np.int32(1), np.minimum(c + d, n - 1)) * (
                    c + d < n
                )
        modulus = n ** min(w, row + 1)
        max_code = modulus - 1
        base = codes.astype(np.int64) * n
        new_codes, new_counts = [], []
        for col in range(n):
            selected = ((mask >> col) & 1) == 0
            if np.any(selected):
                raw = (base[selected] + col) % modulus
                # Identify a state with its mirror image.
                new_codes.append(np.minimum(raw, max_code - raw).astype(dtype))
                new_counts.append(counts[selected])
        codes = np.concatenate(new_codes)
        counts = np.concatenate(new_counts)
        codes, inverse = np.unique(codes, return_inverse=True)
        counts = np.bincount(inverse, weights=counts).astype(np.int64)
    return int(counts.sum())


def S(n):
    return sum(Q(n, w) for w in range(n))


def solve():
    return S(14)


if __name__ == "__main__":
    print(solve())
