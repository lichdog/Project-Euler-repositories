"""Project Euler 820: sum of the n-th decimal digits of reciprocals.
https://projecteuler.net/problem=820

Approach: the n-th digit of 1/k is floor(10 * (10^(n-1) mod k) / k).
For n = 10^7 all residues 10^(n-1) mod k are computed simultaneously by
binary exponentiation on a NumPy int64 array (products stay below
10^14), then the digits are summed.

Answer: 44967734
"""
import numpy as np


def solve(n=10**7):
    k = np.arange(1, n + 1, dtype=np.int64)
    res = np.ones(n, dtype=np.int64) % k
    base = np.full(n, 10, dtype=np.int64) % k
    e = n - 1
    while e:
        if e & 1:
            res = res * base % k
        base = base * base % k
        e >>= 1
    ans = int(((10 * res) // k).sum())
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
