"""Problem 596: Lattice points in a four-dimensional ball of radius 10^8, modulo 1e9+7.
https://projecteuler.net/problem=596
Approach: Jacobi's four-square theorem gives the count as
1 + 8 * sum_{d <= r^2, 4 not dividing d} d * floor(r^2 / d), which splits into
divisor summatories S(N) - 4*S(N/4). Each summatory is evaluated by splitting
at sqrt(N) and grouping equal quotients, vectorised with NumPy.
"""
import numpy as np

MOD = 1_000_000_007
CHUNK = 2_000_000


def divisor_summatory(n):
    """S(n) = sum_{d=1}^n d * floor(n / d), modulo MOD."""
    root = int(n**0.5)
    total = 0
    for start in range(1, root + 1, CHUNK):
        d = np.arange(start, min(root, start + CHUNK - 1) + 1, dtype=np.int64)
        terms = (d % MOD) * ((n // d) % MOD) % MOD
        total = (total + int(terms.sum(dtype=np.int64))) % MOD
    inv2 = (MOD + 1) // 2
    qmax = n // (root + 1)
    for start in range(1, qmax + 1, CHUNK):
        q = np.arange(start, min(qmax, start + CHUNK - 1) + 1, dtype=np.int64)
        right = n // q
        left = n // (q + 1) + 1
        sum_d = (left % MOD + right % MOD) % MOD * ((right - left + 1) % MOD) % MOD
        sum_d = sum_d * inv2 % MOD
        terms = (q % MOD) * sum_d % MOD
        total = (total + int(terms.sum(dtype=np.int64))) % MOD
    return total


def solve(radius=10**8):
    n = radius * radius
    return (1 + 8 * (divisor_summatory(n) - 4 * divisor_summatory(n // 4))) % MOD


if __name__ == "__main__":
    print(solve())
