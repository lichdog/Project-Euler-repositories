"""Problem 918: Sum of a recursively defined sequence up to 10^12.
Approach: The even/odd recurrences give S(2n)=4-a_n and S(2n+1)=4-3a_{n+1};
compute the pair (a_n, a_{n+1}) by halving n recursively.
Answer: -6999033352333308
Link: https://projecteuler.net/problem=918
"""
from functools import lru_cache
import sys

sys.setrecursionlimit(10000)


@lru_cache(maxsize=None)
def _pair(n):
    """Return (a_n, a_{n+1})."""
    if n == 1:
        return (1, 2)
    a, b = _pair(n // 2)
    if n % 2 == 0:
        # n = 2m: a_{2m} = 2a_m, a_{2m+1} = a_m - 3a_{m+1}
        return (2 * a, a - 3 * b)
    # n = 2m+1: a_{2m+1} = a_m - 3a_{m+1}, a_{2m+2} = 2a_{m+1}
    return (a - 3 * b, 2 * b)


def _S(N):
    if N % 2 == 0:
        return 4 - _pair(N // 2)[0]
    return 4 - 3 * _pair(N // 2)[1]


def solve():
    return _S(10**12)


if __name__ == "__main__":
    print(solve())
