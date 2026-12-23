"""Problem 538: Sum of f(U_n) for n=4..3,000,000, where f is the perimeter of the maximum-area quadrilateral from the sequence.
https://projecteuler.net/problem=538
Approach: Incremental search over prefixes.  For a new side x and other sides with sum T, Brahmagupta's formula plus AM-GM bounds the squared area by (T-x)(T+3x)^3/(27*16); this bound, with T the largest valid triple sum from the current top sides, shows only a few hundred prefixes can improve the best quadrilateral, and those are searched exactly over distinct values with the same bound pruning the triple loops.
"""
import bisect
from collections import Counter

import numpy as np


def _sequence(n_max):
    n = np.arange(1, n_max + 1, dtype=np.int64)
    table = np.array([bin(i).count("1") for i in range(256)], dtype=np.int64)

    def bit_count(a):
        return table[a.view(np.uint8).reshape(-1, 8)].sum(axis=1)

    # u_n = 2^B(3n) + 3^B(2n) + B(n+1), and B(2n) = B(n).
    u = (1 << bit_count(3 * n)) + 3 ** bit_count(n) + bit_count(n + 1)
    return u.tolist()


def _area16(x, a, b, c):
    """16 * (cyclic quadrilateral area)^2, or 0 if degenerate/invalid."""
    perimeter = x + a + b + c
    result = 1
    for side in (x, a, b, c):
        factor = perimeter - 2 * side
        if factor <= 0:
            return 0
        result *= factor
    return result


def _bound_exceeds(T, x, best_a):
    """True if the AM-GM bound for triple sum T could beat best_a."""
    return T > x and (T - x) * (T + 3 * x) ** 3 > 27 * best_a


def solve(n_max=3_000_000):
    counts = Counter()
    distinct = []  # sorted ascending
    top_desc = []  # largest 50 sides seen, descending
    best_a = 0
    best_p = 0
    total = 0
    skip_threshold = -1

    def recompute_skip_threshold():
        # For x below the largest side's validity gap, the best triple sum
        # is at most v1+v2+v3; find where the bound with that sum starts to
        # exceed best_a.  Smaller x can be skipped outright.
        nonlocal skip_threshold
        if len(top_desc) < 4:
            skip_threshold = -1
            return
        v0, v1, v2, v3 = top_desc[:4]
        gap = v0 - v1 - v2
        T = v1 + v2 + v3
        lo, hi = 0, (2 * T) // 3 + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if _bound_exceeds(T, mid, best_a):
                hi = mid
            else:
                lo = mid + 1
        skip_threshold = min(gap, lo - 1)

    for idx, x in enumerate(_sequence(n_max), 1):
        if idx >= 4:
            if x > skip_threshold:
                # Largest valid triple sum from the top sides.
                T = None
                for i in range(len(top_desc) - 2):
                    v0, v1, v2 = top_desc[i], top_desc[i + 1], top_desc[i + 2]
                    if v0 < x + v1 + v2:
                        T = v0 + v1 + v2
                        break
                    if not _bound_exceeds(3 * v1, x, best_a):
                        break
                if T is not None and _bound_exceeds(T, x, best_a):
                    # Minimal triple sum that could beat the current best.
                    lo, hi = x, T + 1
                    while lo < hi:
                        mid = (lo + hi) // 2
                        if _bound_exceeds(mid, x, best_a):
                            hi = mid
                        else:
                            lo = mid + 1
                    need = lo
                    values = distinct[::-1]
                    neg_values = [-v for v in values]
                    for ia, a in enumerate(values):
                        if 3 * a < need:
                            break
                        for ib in range(ia, len(values)):
                            b = values[ib]
                            if a + 2 * b < need:
                                break
                            # c must satisfy a+b+c >= need and all Brahmagupta
                            # factors positive: c > |x-a|-b.
                            c_min = max(need - a - b, abs(x - a) - b + 1)
                            ic_end = bisect.bisect_right(neg_values, -c_min) - 1
                            if ic_end < ib:
                                continue
                            # Area is log-concave in c; binary-search where
                            # its derivative changes sign and check nearby
                            # distinct c values exactly.
                            lo, hi = ib, ic_end
                            while lo < hi:
                                mid = (lo + hi) // 2
                                c = values[mid]
                                derivative = (
                                    1 / (a + b + c - x)
                                    + 1 / (x - a + b + c)
                                    + 1 / (x + a - b + c)
                                    - 1 / (x + a + b - c)
                                )
                                if derivative >= 0:
                                    hi = mid
                                else:
                                    lo = mid + 1
                            for ic in range(max(ib, lo - 3), min(ic_end, lo + 3) + 1):
                                c = values[ic]
                                if a == b == c:
                                    if counts[a] < 3:
                                        continue
                                elif a == b:
                                    if counts[a] < 2:
                                        continue
                                elif b == c:
                                    if counts[b] < 2:
                                        continue
                                area = _area16(x, a, b, c)
                                perimeter = x + a + b + c
                                if area > best_a or (
                                    area == best_a and perimeter > best_p
                                ):
                                    best_a, best_p = area, perimeter
                    recompute_skip_threshold()
            total += best_p
        if counts[x] == 0:
            bisect.insort(distinct, x)
        counts[x] += 1
        if len(top_desc) < 50 or x > top_desc[-1]:
            i = 0
            while i < len(top_desc) and top_desc[i] >= x:
                i += 1
            top_desc.insert(i, x)
            del top_desc[50:]
            if i < 4:
                recompute_skip_threshold()
    return total


if __name__ == "__main__":
    print(solve())
