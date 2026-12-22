"""Problem 255: Average the iteration count of a rounded square-root method over 14-digit numbers.
Approach: Process whole intervals of n sharing the current guess, splitting
each interval where ceil(n/x) changes.  Vectorised interval splitting counts
every n exactly, and the final average is rounded with integer arithmetic.
Answer: 4.4474011180
"""
import numpy as np


def total_iterations(digits):
    lo0 = 10 ** (digits - 1)
    hi0 = 10 ** digits
    x0 = (2 * 10 ** ((digits - 1) // 2) if digits % 2
          else 7 * 10 ** ((digits - 2) // 2))
    width = max(1, (hi0 - lo0) // 90)
    total = 0
    for start in range(lo0, hi0, width):
        lo = np.array([start], dtype=np.int64)
        hi = np.array([min(hi0, start + width)], dtype=np.int64)
        x = np.array([x0], dtype=np.int64)
        depth = 0
        while len(lo):
            depth += 1
            c_min = (lo + x - 1) // x
            c_max = (hi - 1 + x - 1) // x
            counts = c_max - c_min + 1
            total_sub = int(counts.sum())
            lo_r = np.repeat(lo, counts)
            hi_r = np.repeat(hi, counts)
            x_r = np.repeat(x, counts)
            starts = np.zeros(len(counts), dtype=np.int64)
            starts[1:] = np.cumsum(counts)[:-1]
            c = (np.repeat(c_min, counts)
                 + np.arange(total_sub, dtype=np.int64)
                 - np.repeat(starts, counts))
            sub_lo = np.maximum(lo_r, (c - 1) * x_r + 1)
            sub_hi = np.minimum(hi_r, c * x_r + 1)
            y = (x_r + c) // 2
            fixed = y == x_r
            if fixed.any():
                total += depth * int(np.sum(sub_hi[fixed] - sub_lo[fixed]))
            keep = ~fixed
            lo, hi, x = sub_lo[keep], sub_hi[keep], y[keep]
    return total, hi0 - lo0


def solve():
    total, count = total_iterations(14)
    scaled = (2 * total * 10 ** 10 + count) // (2 * count)
    return f"{scaled // 10 ** 10}.{scaled % 10 ** 10:010d}"


if __name__ == "__main__":
    print(solve())
