"""Problem 348: Sum of the five smallest palindromes expressible as a square plus a cube in exactly four ways.
https://projecteuler.net/problem=348
Approach: Generate palindromes in increasing order up to a bound and count representations by subtracting each cube and testing for a square, vectorised with NumPy.
"""
import numpy as np


def palindromes(limit):
    result = []
    length = 1
    while 10 ** (length - 1) < limit:
        half_len = (length + 1) // 2
        start = 10 ** (half_len - 1) if half_len > 1 else 1
        for half in range(start, 10**half_len):
            s = str(half)
            p = int(s + (s[-2::-1] if length % 2 else s[::-1]))
            if p >= limit:
                break
            result.append(p)
        length += 1
    return np.array(sorted(result), dtype=np.int64)


def find(limit):
    pals = palindromes(limit)
    counts = np.zeros(len(pals), dtype=np.int64)
    b = 2
    while b**3 < limit:
        start = int(np.searchsorted(pals, b**3 + 2))
        diff = pals[start:] - b**3
        root = np.sqrt(diff.astype(np.float64)).astype(np.int64)
        good = (root * root == diff) | ((root + 1) * (root + 1) == diff)
        counts[start + np.flatnonzero(good)] += 1
        b += 1
    return pals[counts == 4]


def solve():
    limit = 10**9
    while True:
        found = find(limit)
        if len(found) >= 5:
            return int(np.sum(found[:5]))
        limit *= 10


if __name__ == "__main__":
    print(solve())
