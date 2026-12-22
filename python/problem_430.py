"""Problem 430: Expected white disks after 4000 random range flips on 10^10 disks, to 2 decimal places.
https://projecteuler.net/problem=430
Approach: By linearity each disk contributes (1 + (1 - 2p_i)^M) / 2 where p_i is its one-turn flip probability; only disks near the two ends deviate appreciably from one half, and those are summed directly.
"""
import numpy as np

def expected(n, m):
    if n <= 2_000_000:
        i = np.arange(1, n + 1, dtype=np.float64)
        q = 1.0 - 2.0 * (2.0 * i * (n - i + 1.0) - 1.0) / (n * n)
        return float(np.sum(0.5 * (1.0 + q ** m)))
    # Sum both ends; in the middle |q|^m is below exp(-40) at the cutoff.
    cutoff = int(40.0 * n / (4.0 * m)) + 10
    i = np.arange(1, cutoff + 1, dtype=np.float64)
    q = 1.0 - 2.0 * (2.0 * i * (n - i + 1.0) - 1.0) / (float(n) * n)
    return n / 2.0 + float(np.sum(q ** m))

def solve():
    return f"{expected(10 ** 10, 4000):.2f}"

if __name__ == "__main__":
    print(solve())
