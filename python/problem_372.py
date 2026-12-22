"""Problem 372: Lattice points where floor((y/x)^2) is odd in a square.
https://projecteuler.net/problem=372
Approach: For odd m the condition is sqrt(m) <= y/x < sqrt(m+1), so the
answer is a sum of differences of counts F(sqrt(m)) of points below a line.
Those counts reduce to summatory floors of sqrt(m)*x, evaluated for all m
simultaneously by a continued-fraction reciprocity recursion.
"""
import math

import numpy as np


def _isqrt_array(values):
    result = np.sqrt(values.astype(np.longdouble)).astype(np.int64)
    result = np.where((result + 1) * (result + 1) <= values, result + 1, result)
    result = np.where(result * result > values, result - 1, result)
    return result


def _summatory_floor_sqrt(m, n):
    """sum_{x=1}^n floor(sqrt(m) x) for arrays m (nonsquare) and n."""
    m = np.asarray(m, dtype=np.int64)
    n = np.asarray(n, dtype=np.int64).copy()
    u = np.zeros_like(m)
    v = np.ones_like(m)
    total = np.zeros_like(m)
    floor_sqrt_m = _isqrt_array(m)
    sqrt_m = np.sqrt(m.astype(np.longdouble))
    sign = 1
    while np.any(n > 0):
        # alpha = (u + sqrt(m)) / v; subtract its integer part, then use
        # S(delta, n) = n*floor(delta n) - S(1/delta, floor(delta n)).
        a0 = (u + floor_sqrt_m) // v
        total += sign * a0 * (n * (n + 1) // 2)
        u = u - a0 * v
        delta_n = (n.astype(np.longdouble)
                   * (u.astype(np.longdouble) + sqrt_m)
                   / v.astype(np.longdouble))
        new_n = np.floor(delta_n).astype(np.int64)
        total += sign * n * new_n
        sign = -sign
        v = (m - u * u) // v
        u = -u
        n = new_n
    return total


def _count_below_sqrt(m, lo, hi):
    """Points lo<x<=hi, lo<y<=hi with y < sqrt(m) x, for nonsquare m array."""
    m = np.asarray(m, dtype=np.int64)
    x_start = np.maximum(lo + 1, _isqrt_array(lo * lo // m) + 1)
    x_full = _isqrt_array(hi * hi // m)  # floor(hi / sqrt(m))
    x_full = np.minimum(x_full, hi)
    part = (_summatory_floor_sqrt(m, x_full)
            - _summatory_floor_sqrt(m, x_start - 1)
            - lo * np.maximum(0, x_full - x_start + 1))
    rest = (hi - lo) * np.maximum(0, hi - np.maximum(x_full, x_start - 1))
    return part + rest


def _count_below_integer(c, lo, hi):
    """Points lo<x<=hi, lo<y<=hi with y < c x, for integer c."""
    # x where c x - 1 <= lo contribute nothing; where c x - 1 >= hi
    # contribute hi-lo; in between contribute c x - 1 - lo.
    first = max(lo + 1, (lo + 1) // c + 1)
    full_from = max(first, -(-(hi + 1) // c))
    total = (hi - lo) * max(0, hi - full_from + 1)
    last = min(hi, full_from - 1)
    if last >= first:
        count = last - first + 1
        total += c * (first + last) * count // 2 - (lo + 1) * count
    return total


def solve(lo=2_000_000, hi=10 ** 9):
    max_m = (hi // (lo + 1)) ** 2 + 1
    counts = {}
    nonsquare = [m for m in range(1, max_m + 2)
                 if math.isqrt(m) ** 2 != m]
    values = _count_below_sqrt(np.array(nonsquare), lo, hi)
    counts.update({m: int(v) for m, v in zip(nonsquare, values)})
    for m in range(1, max_m + 2):
        root = math.isqrt(m)
        if root * root == m:
            counts[m] = _count_below_integer(root, lo, hi)
    return sum(counts[m + 1] - counts[m]
               for m in range(1, max_m + 1, 2))


if __name__ == "__main__":
    print(solve())
