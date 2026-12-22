"""Problem 452: Number of tuples of length 10^9 with product at most 10^9, modulo 1234567891.
https://projecteuler.net/problem=452
Approach: Only the entries exceeding 1 matter, and there are at most 30 of them.  If A_k(v) counts ordered k-tuples of integers above 1 with product at most v, the answer is sum_k C(10^9,k) A_k(10^9).  The A_k satisfy A_k(v)=sum_{a=2}^v A_{k-1}(floor(v/a)); for v ranging over the distinct values floor(10^9/i) this is a fixed sparse transition (equal quotients grouped), applied repeatedly with 15-bit splitting so int64 sparse products cannot overflow.
Answer: {ans}
"""
import math

import numpy as np
from scipy.sparse import csr_matrix

MOD = 1234567891


def solve(m=10 ** 9, n=10 ** 9):
    s0 = math.isqrt(m)
    vals = list(range(1, s0 + 1)) + [m // i for i in range(s0, 0, -1)
                                     if m // i > s0]
    length = len(vals)
    indptr = np.zeros(length + 1, dtype=np.int64)
    index_parts = []
    count_parts = []
    for row, v in enumerate(vals):
        if v < 2:
            indptr[row + 1] = indptr[row]
            continue
        s = math.isqrt(v)
        a = np.arange(2, min(s, v) + 1, dtype=np.int64)
        q_small = v // a
        if s + 1 <= v:
            q2 = np.arange(1, v // (s + 1) + 1, dtype=np.int64)
            counts2 = v // q2 - np.maximum(s + 1, v // (q2 + 1) + 1) + 1
            keep = counts2 > 0
            q = np.concatenate([q_small, q2[keep]])
            counts = np.concatenate(
                [np.ones(len(a), dtype=np.int64), counts2[keep]])
        else:
            q = q_small
            counts = np.ones(len(a), dtype=np.int64)
        index_parts.append(
            np.where(q <= s0, q - 1, length - m // q).astype(np.int32))
        count_parts.append(counts)
        indptr[row + 1] = indptr[row] + len(q)
    transition = csr_matrix(
        (np.concatenate(count_parts), np.concatenate(index_parts), indptr),
        shape=(length, length))

    current = np.ones(length, dtype=np.int64)  # A_0(v) = 1
    a_values = [1]
    k = 1
    while (1 << k) <= m and k <= n:
        current = (transition @ (current & 0x7FFF)
                   + (transition @ (current >> 15) % MOD) * 32768) % MOD
        a_values.append(int(current[-1]))
        k += 1

    answer = 0
    comb = 1
    for k, a_k in enumerate(a_values):
        if k:
            comb = comb * (n - k + 1) % MOD * pow(k, -1, MOD) % MOD
        answer = (answer + a_k * comb) % MOD
    return answer


if __name__ == "__main__":
    print(solve())
