"""
Project Euler 755: Not Zeckendorf
https://projecteuler.net/problem=755

Count, summed over all values up to 10^13, the representations of an
integer as a sum of distinct terms of 1, 2, 3, 5, 8, ....

Approach: the required sum is exactly the number of subsets of the
Fibonacci numbers (1, 2, 3, 5, ...) whose sum does not exceed the
limit.  Count such subsets by recursion on the largest available
term: either omit it or take it.  Memoisation on (number of terms,
remaining capacity) is very effective here because the Fibonacci
growth makes almost every branch either impossible or unrestricted
(all remaining subsets fit).  This reproduces S(100) = 415 and
S(10^4) = 312807.

Answer: 2877071595975576960
"""

import sys
from functools import lru_cache

sys.setrecursionlimit(10000)


def subset_count(limit: int) -> int:
    fibs = [1, 2]
    while fibs[-1] <= limit:
        fibs.append(fibs[-1] + fibs[-2])
    # Only terms <= limit can occur in a subset with sum <= limit.
    fibs = [f for f in fibs if f <= limit]

    prefix = [0]
    for f in fibs:
        prefix.append(prefix[-1] + f)

    @lru_cache(maxsize=None)
    def count(i: int, capacity: int) -> int:
        """Subsets of fibs[:i] with sum <= capacity."""
        if capacity < 0:
            return 0
        if i == 0:
            return 1
        if capacity >= prefix[i]:
            return 1 << i
        return count(i - 1, capacity) + count(i - 1, capacity - fibs[i - 1])

    return count(len(fibs), limit)


def solve() -> int:
    answer = subset_count(10**13)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
