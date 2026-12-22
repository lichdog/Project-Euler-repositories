"""Problem 459: Number of winning first moves in the flipping game on a million-by-million board.
https://projecteuler.net/problem=459
Approach: The Grundy value of a cell factorises as a nimber product a_i (x) b_j, where a and b are one-dimensional turning-turtles sequences for square and triangular interval lengths respectively: each term is the mex of xor sums over intervals of the allowed lengths ending at that position.  The sequences are computed in blocks, using bitmask presence tables for long intervals.  A move flips a rectangle whose Grundy xor is the nimber product of the xor sums of its row and column intervals, so winning moves are counted from the distributions of interval xor sums in the two sequences and the total board xor.
Answer: {ans}
"""
import numpy as np
from functools import lru_cache

def _sequence(n, kind):
    lengths = []
    w = 1
    while True:
        length = w * w if kind == "square" else w * (w + 1) // 2
        if length > n + 1:
            break
        lengths.append(length)
        w += 1
    small = [length for length in lengths if length <= 1000]
    medium = [length for length in lengths if 1000 < length <= 10000]
    large = [length for length in lengths if length > 10000]
    a = [0] * n
    prefix = [0] * (n + 1)
    # masks[p] has bit prefix[p] set; presence tables are ORs of these rows.
    masks = np.zeros((n + 1, 8), dtype=np.uint64)
    masks[0, 0] = 1
    for block_start in range(0, n, 10000):
        block_end = min(n, block_start + 10000)
        presence = np.zeros((block_end - block_start, 8), dtype=np.uint64)
        for length in large:
            i_start = max(block_start, length - 1)
            if i_start >= block_end:
                break
            presence[i_start - block_start:] |= masks[i_start - length + 1:block_end - length + 1]
        large_bytes = presence.tobytes()
        for sub_start in range(block_start, block_end, 1000):
            sub_end = min(block_end, sub_start + 1000)
            med = np.zeros((sub_end - sub_start, 8), dtype=np.uint64)
            for length in medium:
                i_start = max(sub_start, length - 1)
                if i_start >= sub_end:
                    break
                med[i_start - sub_start:] |= masks[i_start - length + 1:sub_end - length + 1]
            med_bytes = med.tobytes()
            for i in range(sub_start, sub_end):
                pi = prefix[i]
                assert pi < 512
                seen = 0
                for length in small:
                    if length > i + 1:
                        break
                    seen |= 1 << (pi ^ prefix[i - length + 1])
                c = 0
                large_base = (i - block_start) * 64
                med_base = (i - sub_start) * 64
                while True:
                    v = pi ^ c
                    if (not (seen >> c) & 1
                            and not (large_bytes[large_base + v // 8] >> (v % 8)) & 1
                            and not (med_bytes[med_base + v // 8] >> (v % 8)) & 1):
                        break
                    c += 1
                a[i] = c
                prefix[i + 1] = pi ^ c
            values = np.array(prefix[sub_start + 1:sub_end + 1], dtype=np.int64)
            masks[np.arange(sub_start + 1, sub_end + 1), values // 64] = (
                np.uint64(1) << (values % 64).astype(np.uint64))
    return a, prefix

def _interval_counts(prefix, n, kind):
    counts = np.zeros(512, dtype=np.int64)
    p = np.array(prefix, dtype=np.int64)
    w = 1
    while True:
        length = w * w if kind == "square" else w * (w + 1) // 2
        if length > n:
            break
        xors = p[length:n + 1] ^ p[0:n + 1 - length]
        counts += np.bincount(xors, minlength=512)
        w += 1
    return counts

@lru_cache(maxsize=None)
def _nim_mul(x, y):
    if x == 0 or y == 0:
        return 0
    if x == 1:
        return y
    if y == 1:
        return x
    # Smallest Fermat power 2,4,16,256,... exceeding both factors.
    n = 2
    while n <= max(x, y):
        n *= n
    h = int(n ** 0.5)
    xh, xl = divmod(x, h)
    yh, yl = divmod(y, h)
    high = _nim_mul(xh, yh) ^ _nim_mul(xh, yl) ^ _nim_mul(xl, yh)
    low = _nim_mul(_nim_mul(xh, yh), h // 2) ^ _nim_mul(xl, yl)
    return high * h ^ low

def solve(n=1000000):
    _, prefix_a = _sequence(n, "square")
    _, prefix_b = _sequence(n, "tri")
    counts_a = _interval_counts(prefix_a, n, "square")
    counts_b = _interval_counts(prefix_b, n, "tri")
    total = _nim_mul(prefix_a[n], prefix_b[n])
    answer = 0
    for u in range(512):
        if counts_a[u] == 0:
            continue
        for v in range(512):
            if counts_b[v] and _nim_mul(u, v) == total:
                answer += int(counts_a[u]) * int(counts_b[v])
    return answer

if __name__ == "__main__":
    print(solve())
