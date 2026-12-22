"""Problem 268: Count numbers below 10^16 divisible by at least four distinct primes below 100.
Approach: Inclusion-exclusion over subsets of the 25 primes below 100, using
the binomial identity for at least four distinct prime factors.  Subset
products are split meet-in-the-middle and summed in vectorised blocks.
Answer: 785478606870985
"""
from collections import defaultdict
from math import comb

import numpy as np

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
          61, 67, 71, 73, 79, 83, 89, 97]


def subsets(primes):
    values = [(1, 0)]
    for p in primes:
        values += [(value * p, k + 1) for value, k in values]
    return values


def solve():
    limit = 10 ** 16
    left = subsets(PRIMES[:12])
    groups = defaultdict(list)
    for value, k in subsets(PRIMES[12:]):
        if value < limit:
            groups[k].append(value)
    groups = {k: np.array(sorted(values), dtype=np.int64)
              for k, values in groups.items()}
    sums = [0] * 26
    for a, ka in left:
        if a >= limit:
            continue
        threshold = (limit - 1) // a
        for kb, array in groups.items():
            index = np.searchsorted(array, threshold, side="right")
            if index:
                sums[ka + kb] += int(np.sum((limit - 1) // (a * array[:index])))
    return sum(((-1) ** (k - 4)) * comb(k - 1, 3) * sums[k]
               for k in range(4, 26))


if __name__ == "__main__":
    print(solve())
