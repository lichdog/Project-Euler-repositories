"""Problem 367: Expected shuffles in a three-element variant of bozo sort.
https://projecteuler.net/problem=367
Approach: The expected remaining shuffles depend only on the permutation's
cycle type.  Transitions between the 56 cycle types of 11 elements are
enumerated from a representative of each type, and the resulting linear
system is solved.
"""
import itertools
from collections import Counter

import numpy as np


def _partitions(n, max_part=None):
    if n == 0:
        yield ()
        return
    if max_part is None:
        max_part = n
    for first in range(min(n, max_part), 0, -1):
        for rest in _partitions(n - first, first):
            yield (first,) + rest


def _cycle_type(perm):
    seen = [False] * len(perm)
    lengths = []
    for i in range(len(perm)):
        if seen[i]:
            continue
        length = 0
        j = i
        while not seen[j]:
            seen[j] = True
            j = perm[j]
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def _representative(cycle_type):
    perm = []
    start = 0
    for length in cycle_type:
        perm.extend(list(range(start + 1, start + length)) + [start])
        start += length
    return perm


def solve(n=11):
    types = list(_partitions(n))
    index = {t: i for i, t in enumerate(types)}
    identity = tuple([1] * n)
    # Operations: choose 3 positions and permute them uniformly.
    operations = []
    for positions in itertools.combinations(range(n), 3):
        for shuffled in itertools.permutations(positions):
            sigma = list(range(n))
            for pos, new_pos in zip(positions, shuffled):
                sigma[pos] = new_pos
            operations.append(sigma)
    # Linear system E = 1 + P E for non-identity types.
    unknowns = [t for t in types if t != identity]
    u_index = {t: i for i, t in enumerate(unknowns)}
    matrix = np.eye(len(unknowns))
    rhs = np.ones(len(unknowns))
    for cycle_type in unknowns:
        perm = _representative(cycle_type)
        counts = Counter()
        for sigma in operations:
            new_perm = [perm[sigma[i]] for i in range(n)]
            counts[_cycle_type(new_perm)] += 1
        row = u_index[cycle_type]
        for new_type, count in counts.items():
            if new_type != identity:
                matrix[row, u_index[new_type]] -= count / len(operations)
    expectations = np.linalg.solve(matrix, rhs)
    exp_by_type = {identity: 0.0}
    exp_by_type.update(zip(unknowns, expectations))
    # Average over all permutations, weighted by cycle-class sizes.
    total = 0.0
    import math
    for cycle_type in types:
        counts = Counter(cycle_type)
        class_size = math.factorial(n)
        for length, multiplicity in counts.items():
            class_size //= (length ** multiplicity) * math.factorial(multiplicity)
        total += class_size * exp_by_type[cycle_type]
    average = total / math.factorial(n)
    return int(round(average)) if n == 11 else average


if __name__ == "__main__":
    print(solve())
