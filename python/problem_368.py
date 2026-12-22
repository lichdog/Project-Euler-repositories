"""Problem 368: Sum of reciprocals avoiding three equal consecutive digits.
https://projecteuler.net/problem=368
Approach: Split numbers by a six-digit prefix.  For each automaton state
(last digit and run length), moments of all suffixes are obtained from
linear systems, and the reciprocal is expanded in the prefix value.
"""
import math

import numpy as np


def _solve_linear(matrix, rhs):
    """Gaussian elimination in long double for a small dense system."""
    n = len(rhs)
    aug = np.hstack([matrix.astype(np.longdouble),
                     rhs.astype(np.longdouble).reshape(n, 1)])
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r, col]))
        aug[[col, pivot]] = aug[[pivot, col]]
        aug[col] /= aug[col, col]
        for row in range(n):
            if row != col and aug[row, col] != 0:
                aug[row] -= aug[row, col] * aug[col]
    return aug[:, n]


def solve(prefix_len=6, terms=5):
    # States: (last digit, run length 1 or 2), index last*2 + run-1.
    transitions = []  # per state, list of (digit, next_state)
    for last in range(10):
        for run in (1, 2):
            trans = []
            for d in range(10):
                if run == 2 and d == last:
                    continue
                next_run = 2 if d == last else 1
                trans.append((d, d * 2 + next_run - 1))
            transitions.append(trans)
    # C[j][state] as derived in the module approach.
    C = []
    trans_matrix = np.zeros((20, 20), dtype=np.longdouble)
    for s, trans in enumerate(transitions):
        for _, ns in trans:
            trans_matrix[s, ns] += 1
    for j in range(terms):
        rhs = np.zeros(20, dtype=np.longdouble)
        if j == 0:
            rhs[:] = 1
        for s, trans in enumerate(transitions):
            total = np.longdouble(0)
            for d, ns in trans:
                for t in range(j):
                    total += math.comb(j, t) * (d ** (j - t)) * C[t][ns]
            rhs[s] += total / np.longdouble(10) ** (j + 1)
        matrix = np.eye(20, dtype=np.longdouble) - trans_matrix / np.longdouble(10) ** (j + 1)
        C.append(_solve_linear(matrix, rhs))
    C = np.array(C)  # terms x states

    # Numbers with fewer than prefix_len digits, summed directly.
    total = np.longdouble(0)
    limit = 10 ** prefix_len
    numbers = np.arange(1, 10 ** (prefix_len - 1), dtype=np.int64)
    digits = np.stack([(numbers // 10 ** k) % 10
                       for k in range(prefix_len - 1, -1, -1)], axis=1)
    # Validity for shorter numbers: check triples in the decimal string
    # without leading zeros by masking positions above the first digit.
    valid = np.ones(len(numbers), dtype=bool)
    for start in range(prefix_len - 2):
        triple = (digits[:, start] == digits[:, start + 1]) & \
                 (digits[:, start + 1] == digits[:, start + 2])
        # A triple entirely in leading zeros does not count; it is a real
        # triple only if the number has a digit at or before `start`.
        has_digit = numbers >= 10 ** (prefix_len - 1 - start)
        valid &= ~(triple & has_digit)
    total += np.sum(1.0 / numbers[valid].astype(np.longdouble))

    # Prefixes with exactly prefix_len digits.
    prefixes = np.arange(10 ** (prefix_len - 1), limit, dtype=np.int64)
    p_digits = np.stack([(prefixes // 10 ** k) % 10
                         for k in range(prefix_len - 1, -1, -1)], axis=1)
    p_valid = np.ones(len(prefixes), dtype=bool)
    for start in range(prefix_len - 2):
        p_valid &= ~((p_digits[:, start] == p_digits[:, start + 1]) &
                     (p_digits[:, start + 1] == p_digits[:, start + 2]))
    prefixes = prefixes[p_valid]
    p_digits = p_digits[p_valid]
    last = p_digits[:, -1]
    run = np.where(p_digits[:, -1] == p_digits[:, -2], 2, 1)
    state = last * 2 + run - 1
    inv_a = 1.0 / prefixes.astype(np.longdouble)
    power = inv_a.copy()
    for j in range(terms):
        coeff = C[j][state]
        term = np.sum(coeff * power)
        total += term if j % 2 == 0 else -term
        power *= inv_a
    return f"{float(total):.10f}"


if __name__ == "__main__":
    print(solve())
