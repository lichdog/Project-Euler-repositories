"""
Project Euler 775: Saving Paper
https://projecteuler.net/problem=775

Total paper saved, summed over n up to 10^16, by wrapping n unit
cubes together in their most compact arrangement instead of
separately, modulo 1,000,000,007.

Approach: the saving for n cubes is 6n - S(n), where S(n) is the
minimum surface area of a polycube of n cubes.  Writing
n = m^3 + r, an optimal shape is obtained from the m-cube by adding
compact layers to its faces in order of increasing face area
(m x m, then m x (m+1), then (m+1) x (m+1)).  A full layer adds the
perimeter of the face; a partial layer of r cubes adds the minimum
perimeter of an r-cell polyomino, which is 4s-2 or 4s according as
r <= s(s-1) or r > s(s-1) where s = ceil(sqrt(r)).  Summing the
polyomino perimeters has a closed form, so each block
[m^3, (m+1)^3) is summed in O(1) and there are only about 215443
blocks.  This reproduces G(18) = 530 and
G(10^6) mod 1,000,000,007 = 951640919.

Answer: 946791106
"""

import math

MOD = 1_000_000_007


def perimeter_sum(limit: int) -> int:
    """Sum of minimum polyomino perimeters for 1..limit cells."""
    if limit <= 0:
        return 0
    s = math.isqrt(limit)
    if s * s < limit:
        s += 1
    # Complete blocks for cell counts in ((t-1)^2, t^2], t < s:
    # (t-1) values with perimeter 4t-2 and t values with perimeter 4t.
    t = s - 1
    total = 8 * t * (t + 1) * (2 * t + 1) // 6 - 3 * t * (t + 1) + 2 * t
    count = limit - (s - 1) ** 2
    first = min(count, s - 1)
    total += first * (4 * s - 2) + (count - first) * (4 * s)
    return total


def block_surface_sum(m: int) -> int:
    """Sum of S(n) for n in [m^3, (m+1)^3)."""
    total = (m * m + 1) * 6 * m * m + perimeter_sum(m * m)
    total += m * (m + 1) * (6 * m * m + 4 * m) + perimeter_sum(m * (m + 1))
    count = (m + 1) ** 2 - 1
    total += count * (6 * m * m + 8 * m + 2) + perimeter_sum(count)
    return total


def total_saving(n: int) -> int:
    m = round(n ** (1 / 3))
    while (m + 1) ** 3 <= n:
        m += 1
    while m**3 > n:
        m -= 1
    surface = sum(block_surface_sum(i) for i in range(m))
    # Partial block starting at m^3.
    remainder = n - m**3
    first = min(remainder, m * m)
    surface += (first + 1) * 6 * m * m + perimeter_sum(first)
    remainder -= m * m
    if remainder > 0:
        second = min(remainder, m * (m + 1))
        surface += second * (6 * m * m + 4 * m) + perimeter_sum(second)
        remainder -= m * (m + 1)
        if remainder > 0:
            surface += remainder * (6 * m * m + 8 * m + 2)
            surface += perimeter_sum(remainder)
    return 3 * n * (n + 1) - surface


def solve() -> int:
    answer = total_saving(10**16) % MOD
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
