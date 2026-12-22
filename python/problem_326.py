"""Problem 326: Count subarrays of a recursively defined sequence whose sum is divisible by a given modulus.
https://projecteuler.net/problem=326
Approach: The sequence has a period-six linear formula in blocks, giving quadratic prefix sums; count equal prefix residues modulo M using periodicity in the block index.
"""
import numpy as np


def f(N, M):
    # Prefix sums P_i = a_1 + ... + a_i, with P_0 = 0.  In block k
    # (indices 6k+r), P_{6k+r} = 9k^2 + coeff[r]*k + const[r], which
    # follows by induction from a_{6k+1}=4k+1, a_{6k+2}=3k+1,
    # a_{6k+3}=k, a_{6k+4}=6k+3, a_{6k+5}=k, a_{6k+6}=3k+3.
    coeff = (-1, 3, 6, 7, 13, 14)
    const = (0, 1, 2, 2, 5, 5)
    freq = np.zeros(M, dtype=np.int64)
    for r in range(6):
        if r > N:
            continue
        kmax = (N - r) // 6
        count = kmax + 1
        full, rem = divmod(count, M)
        if full:
            k = np.arange(M, dtype=np.int64)
            residues = (9 * k * k + coeff[r] * k + const[r]) % M
            freq += full * np.bincount(residues, minlength=M)
        if rem:
            k = np.arange(full * M, count, dtype=np.int64)
            residues = (9 * k * k + coeff[r] * k + const[r]) % M
            freq += np.bincount(residues, minlength=M)
    return sum(int(v) * (int(v) - 1) // 2 for v in freq)


def solve():
    return f(10**12, 10**6)


if __name__ == "__main__":
    print(solve())
