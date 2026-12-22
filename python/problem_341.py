"""Problem 341: Sum of Golomb's self-describing sequence at cubes below 10^18.
https://projecteuler.net/problem=341
Approach: Generate the sequence directly to 15 million by runs, use prefix sums to evaluate S(k)=sum_{i<=k}G(i) for huge k in O(1), and invert S at each cube starting from the asymptotic estimate.
"""
import math
import numpy as np


def solve():
    limit = 15_000_000
    small = 200_000
    a_small = [0] * (small + 1)
    a_small[1] = 1
    for n in range(2, small + 1):
        a_small[n] = 1 + a_small[n - a_small[a_small[n - 1]]]
    a_small_np = np.array(a_small, dtype=np.int64)
    s_small = np.cumsum(a_small_np)
    runs = int(np.searchsorted(s_small, limit)) + 1
    direct = np.empty(limit + 1, dtype=np.int64)
    direct[0] = 0
    direct[1:] = np.repeat(
        np.arange(1, runs + 1, dtype=np.int64), a_small_np[1:runs + 1]
    )[:limit]
    prefix = np.cumsum(direct)          # S(m) for m <= limit
    weighted = np.cumsum(np.arange(limit + 1, dtype=np.int64) * direct)

    def prefix_sum(k):
        """Return S(k) and G(k) for huge k, vectorised over k."""
        m = np.searchsorted(prefix, k, side="left")  # G(k)
        mm = np.maximum(m, 1)
        value = weighted[mm - 1] + mm * (k - prefix[mm - 1])
        return np.where(k == 0, 0, value), m

    n = np.arange(1, 1_000_000, dtype=np.int64)
    cubes = n**3
    phi = (1 + math.sqrt(5)) / 2
    constant = phi ** (2 - phi)
    k = np.maximum(
        1, np.rint(constant * np.power(cubes.astype(np.float64), phi - 1)).astype(np.int64)
    )
    for _ in range(100):
        sk, m = prefix_sum(k)
        skm1, _ = prefix_sum(k - 1)
        low = sk < cubes
        high = skm1 >= cubes
        if not low.any() and not high.any():
            break
        if low.any():
            deficit = cubes[low] - sk[low]
            k[low] += np.maximum(1, deficit // (m[low] + 10))
        if high.any():
            excess = skm1[high] - cubes[high] + 1
            k[high] -= np.maximum(1, excess // (m[high] + 10))
    else:
        raise RuntimeError("Golomb inversion did not converge")
    return int(k.sum())


if __name__ == "__main__":
    print(solve())
