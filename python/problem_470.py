"""Problem 470: Sum over die sizes and integer turn costs of the optimal expected profit in Super Ramvok, rounded to the nearest integer.
https://projecteuler.net/problem=470
Approach: For a fixed set of visible faces, one Ramvok game is an optimal-stopping problem whose value is computed from the successive expectations of the maximum roll.  In Super Ramvok the visible set performs a birth-death walk on its size, so the total expectation is the sum over subset sizes of the expected number of visits to that size times the average one-game value over subsets of that size.  Subset values for all subsets of {1,...,20} are evaluated together with NumPy, and visit counts come from the birth-death transition equations.
Answer: {ans}
"""
import math
import numpy as np

def _subset_reward_sums(max_face=20, max_cost=20):
    """sums[max_face_value, size, cost] over subsets with that maximum/size."""
    sums = np.zeros((max_face + 1, max_face + 1, max_cost + 1), dtype=np.longdouble)
    popcount = np.array([bin(i).count("1") for i in range(256)], dtype=np.int64)
    chunk = 65536
    for start in range(1, 1 << max_face, chunk):
        masks = np.arange(start, min(start + chunk, 1 << max_face), dtype=np.int64)
        size = popcount[masks.view(np.uint8).reshape(-1, 8)].sum(axis=1)
        maximum = np.zeros(len(masks), dtype=np.int64)
        for face in range(1, max_face + 1):
            maximum = np.where((masks >> (face - 1)) & 1, face, maximum)
        best = np.zeros((len(masks), max_cost + 1), dtype=np.longdouble)
        best[:, 0] = maximum
        # p = expected accepted roll with t turns remaining, built up in t.
        # For cost >= 1 only t <= 20 can beat stopping immediately, since
        # the prize is at most 20.
        p = np.zeros(len(masks), dtype=np.longdouble)
        for t in range(1, 21):
            expected_max = np.zeros(len(masks), dtype=np.longdouble)
            for face in range(1, max_face + 1):
                present = ((masks >> (face - 1)) & 1).astype(bool)
                expected_max += np.where(present, np.maximum(face, p), 0)
            p = expected_max / size
            for cost in range(1, max_cost + 1):
                np.maximum(best[:, cost], p - cost * t, out=best[:, cost])
        index = maximum * (max_face + 1) + size
        for cost in range(max_cost + 1):
            sums[:, :, cost] += np.bincount(
                index, weights=best[:, cost].astype(np.float64),
                minlength=(max_face + 1) ** 2).reshape(max_face + 1, max_face + 1)
    return sums

def _visit_counts(d):
    """Expected visits to each subset size, starting from the full set."""
    # h[k] for k=1..d; h = e_d + P^T h for the birth-death walk on size.
    matrix = np.eye(d, dtype=np.longdouble)
    for state in range(1, d + 1):
        matrix[state - 2, state - 1] -= state / d if state > 1 else 0
        if state < d:
            matrix[state, state - 1] -= (d - state) / d
    rhs = np.zeros(d, dtype=np.longdouble)
    rhs[d - 1] = 1
    return np.linalg.solve(matrix.astype(np.float64), rhs.astype(np.float64))

def _super_ramvok(sums, d, cost):
    visits = _visit_counts(d)
    total = 0.0
    for size in range(1, d + 1):
        subset_sum = sums[:d + 1, size, cost].sum()
        average = subset_sum / math.comb(d, size)
        total += visits[size - 1] * float(average)
    return total

def solve(n=20):
    sums = _subset_reward_sums(n, n)
    total = sum(_super_ramvok(sums, d, cost)
                for d in range(4, n + 1) for cost in range(0, n + 1))
    return int(math.floor(total + 0.5))

if __name__ == "__main__":
    print(solve())
