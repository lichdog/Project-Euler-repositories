"""Problem 254: Sum the digit sums of the smallest numbers with given digit-factorial digit sums.
Approach: Search over m=f(n).  For fixed m the shortest n comes from the
factorial-base expansion of m, with a lexicographic tie-break.  Vectorised
enumeration covers digit sums up to 62; larger digit sums need only the
smallest m with that digit sum and a few neighbours.
Answer: 8184523820510
"""
from math import factorial

import numpy as np

FACTORIALS = [factorial(d) for d in range(10)]


def smallest_with_digit_sum(i):
    t, r = divmod(i, 9)
    return int("9" * t) if r == 0 else int(str(r) + "9" * t)


def score_of_m(m):
    q, r = divmod(m, FACTORIALS[9])
    length = q
    digit_sum = 9 * q
    counts = {}
    for d in range(8, 0, -1):
        counts[d], r = divmod(r, FACTORIALS[d])
        length += counts[d]
        digit_sum += d * counts[d]
    tie = 0
    for d in range(1, 9):
        tie = tie * 9 + counts[d]
    return length * 100_000_000 - tie, digit_sum


def solve():
    best_score = {}
    best_digit_sum = {}
    bound = np.zeros(63, dtype=np.int64)
    for i in range(1, 63):
        bound[i] = smallest_with_digit_sum(i) + 37 * FACTORIALS[9]
    max_m = int(bound[62])
    table = np.array([sum(map(int, str(x))) for x in range(10000)],
                     dtype=np.int64)
    chunk = 2_000_000
    for lo in range(1, max_m + 1, chunk):
        hi = min(max_m, lo + chunk - 1)
        m = np.arange(lo, hi + 1, dtype=np.int64)
        digit_sum = table[m % 10000] + table[m // 10000]
        mask = ((digit_sum >= 1) & (digit_sum <= 62)
                & (m <= bound[np.minimum(digit_sum, 62)]))
        m, digit_sum = m[mask], digit_sum[mask]
        if len(m) == 0:
            continue
        q = m // FACTORIALS[9]
        r = m % FACTORIALS[9]
        length = q.copy()
        sg = 9 * q
        counts = {}
        for d in range(8, 0, -1):
            counts[d] = r // FACTORIALS[d]
            r %= FACTORIALS[d]
            length = length + counts[d]
            sg = sg + d * counts[d]
        tie = np.zeros(len(m), dtype=np.int64)
        for d in range(1, 9):
            tie = tie * 9 + counts[d]
        score = length * 100_000_000 - tie
        order = np.lexsort((score, digit_sum))
        uniq, first = np.unique(digit_sum[order], return_index=True)
        for i, index in zip(uniq.tolist(), first.tolist()):
            j = order[index]
            if i not in best_score or score[j] < best_score[i]:
                best_score[i] = int(score[j])
                best_digit_sum[i] = int(sg[j])
    for i in range(63, 151):
        candidates = [smallest_with_digit_sum(i)]
        if i <= 71:
            for pos in range(7):
                digits = ["9"] * 7
                digits[pos] = "8"
                candidates.append(candidates[0] + int("".join(digits)) + 1)
        best_digit_sum[i] = min((score_of_m(m) for m in candidates))[1]
    return sum(best_digit_sum.values())


if __name__ == "__main__":
    print(solve())
