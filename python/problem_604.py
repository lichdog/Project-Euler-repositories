"""Problem 604: Maximum lattice points on a strictly convex increasing
graph inside an N x N square, for N = 10^18.
https://projecteuler.net/problem=604
Approach: Consecutive points differ by primitive vectors (a, b) with
a, b >= 1 and distinct slopes; the sums of the a's and of the b's are at
most N. For a given number of steps the total a+b is minimised by taking
primitive vectors with smallest a+b first, and whole levels a+b = s are
symmetric in a and b. There are phi(s) such vectors at level s, with
a-sum s*phi(s)/2. A partial final level is balanced by taking unit
residues modulo s in symmetric pairs (plus possibly one near s/2).
"""
import math

import numpy as np


def phi_upto(limit):
    phi = np.arange(limit + 1, dtype=np.int64)
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    for p in range(2, limit + 1):
        if sieve[p]:
            phi[p::p] -= phi[p::p] // p
    return phi


def max_points(n):
    # Level bound: cumulative a-sum up to level T is about T^3 / pi^2.
    limit = int((math.pi**2 * n) ** (1 / 3)) + 100
    limit = max(limit, 10)
    while True:
        phi = phi_upto(limit)
        levels = np.arange(limit + 1, dtype=np.int64)
        a_sum = np.cumsum(levels * phi // 2)
        if a_sum[-1] > n:
            break
        limit *= 2
    # Largest whole level T with cumulative a-sum <= n (levels start at 2;
    # level 0 and 1 contribute nothing).
    t = int(np.searchsorted(a_sum, n, side="right")) - 1
    count = int(np.cumsum(phi)[t]) - 1  # exclude level 1, which is empty
    remaining = n - int(a_sum[t])
    s = t + 1
    if s >= 2 and remaining > 0:
        units = int(phi[s])
        # Even number of extra vectors: symmetric pairs, cost s per pair
        # on each side.
        best = 2 * min(remaining // s, units // 2)
        # Odd number: pairs plus one unit residue closest to s/2.
        a = s // 2
        while a >= 1 and math.gcd(a, s) != 1:
            a -= 1
        if a >= 1:
            cost = s - a
            if remaining >= cost:
                pairs = min((remaining - cost) // s, max(units // 2 - 1, 0))
                best = max(best, 2 * pairs + 1)
        count += best
    return count + 1


def solve():
    return max_points(10**18)


if __name__ == "__main__":
    print(solve())
