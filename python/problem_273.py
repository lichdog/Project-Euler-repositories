"""Problem 273: Sum the smaller components in sum-of-two-squares representations.
Approach: For each prime p=1 mod 4 below 150 write p as a Gaussian integer
norm.  Choosing each prime's Gaussian factor, its conjugate, or neither gives
every representation twice, so half the sum of min(|Re|,|Im|) over all
choices, evaluated meet-in-the-middle, is the answer.
Answer: 2032447591196869022
"""
from math import isqrt

import numpy as np


def gaussian_factor(p):
    for u in range(isqrt(p), 0, -1):
        v2 = p - u * u
        v = isqrt(v2)
        if v * v == v2:
            return u, v
    raise ValueError(p)


def states(primes):
    values = [(1, 0)]
    for p in primes:
        u, v = gaussian_factor(p)
        new_values = list(values)
        for x, y in values:
            new_values.append((x * u - y * v, x * v + y * u))
            new_values.append((x * u + y * v, -x * v + y * u))
        values = new_values
    return np.array(values, dtype=np.int64)


def solve():
    primes = [p for p in range(5, 150)
              if p % 4 == 1 and all(p % d for d in range(2, isqrt(p) + 1))]
    left = states(primes[:8])
    right = states(primes[8:])
    total = 0
    for start in range(0, len(left), 512):
        a = left[start:start + 512]
        x = (a[:, 0][:, None] * right[:, 0][None, :]
             - a[:, 1][:, None] * right[:, 1][None, :])
        y = (a[:, 0][:, None] * right[:, 1][None, :]
             + a[:, 1][:, None] * right[:, 0][None, :])
        smaller = np.minimum(np.abs(x), np.abs(y))
        total += (int(np.sum(smaller // 1_000_000_000)) * 1_000_000_000
                  + int(np.sum(smaller % 1_000_000_000)))
    return total // 2


if __name__ == "__main__":
    print(solve())
