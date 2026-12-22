"""Problem 463: Last nine digits of the summatory function of the given divide-and-conquer recurrence at 3^37.
https://projecteuler.net/problem=463
Approach: Let S(N) be the sum of f up to N and A(N) the sum over odd arguments.  Splitting into even and odd parts, and odd parts by their residue modulo 4, expresses S(N) and A(N) through values at roughly N/2 and N/4; memoised recursion therefore visits only O(log^2 N) arguments, with exact integer arithmetic.
Answer: {ans}
"""
from functools import lru_cache

@lru_cache(maxsize=None)
def _s(n):
    if n <= 0:
        return 0
    return _s(n // 2) + _a(n)

@lru_cache(maxsize=None)
def _a(n):
    if n <= 0:
        return 0
    total = 1  # f(1)
    if n >= 3:
        total += 3  # f(3)
    n1 = (n - 1) // 4
    if n1 >= 1:
        total += 2 * (_a(2 * n1 + 1) - 1) - _s(n1)
    n3 = (n - 3) // 4
    if n3 >= 1:
        total += 3 * (_a(2 * n3 + 1) - 1) - 2 * _s(n3)
    return total

def solve(n=3 ** 37):
    return f"{_s(n) % 10 ** 9:09d}"

if __name__ == "__main__":
    print(solve())
