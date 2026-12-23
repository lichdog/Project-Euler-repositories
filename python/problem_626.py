"""Problem 626: Number of equivalence classes of 20x20 binary matrices.
https://projecteuler.net/problem=626
Approach: Burnside's lemma for row/column permutations and flips.  For fixed
row and column cycle types the number of fixed matrices is a power of two
times the number of assignments to the cycle-flip parities satisfying the
consistency conditions; those conditions collapse according to the 2-adic
valuations of the cycle lengths.  Summing over the 627 partitions of 20
for each of the rows and columns gives the exact count.
"""
import math
from collections import Counter

import numpy as np


def partitions(n, max_part=None):
    if n == 0:
        yield []
        return
    if max_part is None:
        max_part = n
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield [first] + rest


def v2(x):
    return (x & -x).bit_length() - 1


def count_classes(n):
    parts = list(partitions(n))
    p = len(parts)
    counts = np.zeros((p, n + 1), dtype=np.int64)  # counts[i, a] = #parts of size a
    level_counts = np.zeros((p, 6), dtype=np.int64)  # by v2 of part size
    cycle_count = []
    num_cycles = []
    min_level = []
    for i, part in enumerate(parts):
        for a in part:
            counts[i, a] += 1
            level_counts[i, v2(a)] += 1
        denom = 1
        for length, c in Counter(part).items():
            denom *= length**c * math.factorial(c)
        cycle_count.append(math.factorial(n) // denom)
        num_cycles.append(len(part))
        min_level.append(min(v2(a) for a in part))
    # cell_cycles[i, j] = sum over row/col cycles of gcd of their lengths.
    gcd_table = np.array(
        [[math.gcd(a, b) for b in range(n + 1)] for a in range(n + 1)],
        dtype=np.int64,
    )
    cell_cycles = counts @ gcd_table @ counts.T
    # free[i, j] = number of free parity variables for row type i, col type j.
    # If min row level < min col level, the free variables are the row cycles
    # whose level is below the min col level (and symmetrically); if the
    # minima agree there is exactly one free variable.
    free = np.zeros((p, p), dtype=np.int64)
    # prefix_level[i, t] = #cycles of type i with level < t
    prefix_level = np.zeros((p, 7), dtype=np.int64)
    for t in range(7):
        prefix_level[:, t] = level_counts[:, :t].sum(axis=1)
    for i in range(p):
        for j in range(p):
            if min_level[i] < min_level[j]:
                free[i, j] = prefix_level[i, min_level[j]]
            elif min_level[j] < min_level[i]:
                free[i, j] = prefix_level[j, min_level[i]]
            else:
                free[i, j] = 1
    # c(n) = sum_{i,j} cycle_count[i]*cycle_count[j] * 2^(cell-R-C) * 2^free
    #        / (n!^2)
    # Multiply through by 2*(n!^2) to keep everything integral; the exponent
    # cell-R-C+free+1 is always >= 0 since cell >= R*C.
    total = 0
    for i in range(p):
        ri = num_cycles[i]
        ci = cycle_count[i]
        for j in range(p):
            exponent = int(cell_cycles[i, j]) - ri - num_cycles[j] + int(free[i, j]) + 1
            total += ci * cycle_count[j] * (1 << exponent)
    denom = 2 * math.factorial(n) ** 2
    assert total % denom == 0
    return total // denom


def solve():
    return count_classes(20) % 1001001011


if __name__ == "__main__":
    print(solve())
