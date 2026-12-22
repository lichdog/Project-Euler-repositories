"""Problem 352: Optimal pooled blood testing expected test count.
https://projecteuler.net/problem=352
Approach: Dynamic programming over flock size, with states for an unknown
flock and a flock known to contain an infected sheep.  All fifty infection
rates are processed together with NumPy; pool sizes are capped well above
the observed optimum (at most 101) and the cap is raised if ever hit.
"""
import numpy as np


def _expected(n, rates, cap):
    rates = np.asarray(rates, dtype=float)
    q = 1.0 - rates
    count = len(rates)
    unknown = np.zeros((count, n + 1))
    infected = np.zeros((count, n + 1))
    if n >= 1:
        unknown[:, 1] = 1.0
    qpow = q[:, None] ** np.arange(n + 1)[None, :]
    rows = np.arange(count)
    cap_hit = False
    for s in range(2, n + 1):
        k = np.arange(1, min(s - 1, cap) + 1)
        denom = 1.0 - qpow[:, s:s + 1]
        values = (1.0
                  + (qpow[:, k] * (1.0 - qpow[:, s - k]) / denom)
                  * infected[:, s - k]
                  + ((1.0 - qpow[:, k]) / denom)
                  * (infected[:, k] + unknown[:, s - k]))
        j = np.argmin(values, axis=1)
        infected[:, s] = values[rows, j]
        if s > cap and np.any(k[j] == cap):
            cap_hit = True
        k = np.arange(1, min(s, cap) + 1)
        values = 1.0 + unknown[:, s - k] + (1.0 - qpow[:, k]) * infected[:, k]
        j = np.argmin(values, axis=1)
        unknown[:, s] = values[rows, j]
        if s > cap and np.any(k[j] == cap):
            cap_hit = True
    return unknown[:, n], cap_hit


def solve():
    rates = [i / 100 for i in range(1, 51)]
    cap = 300
    while True:
        values, cap_hit = _expected(10000, rates, cap)
        if not cap_hit:
            break
        cap *= 2
    return f"{values.sum():.6f}"


if __name__ == "__main__":
    print(solve())
