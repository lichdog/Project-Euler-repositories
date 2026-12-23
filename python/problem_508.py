"""Problem 508: Sum of base (i-1) digit counts over a square of Gaussian integers.
https://projecteuler.net/problem=508
Approach: Two division steps by i-1 send (a, b) to (-floor(b/2), floor(a/2) or ceil(a/2) according to the parity of b), contributing the two digits (a+b) mod 2 and b mod 2.  Summing over a rectangle therefore splits into four parity classes, each mapping to a half-size rectangle; memoised recursion over rectangles evaluates the sum for L = 10^15.
"""
from functools import lru_cache
import sys

sys.setrecursionlimit(10000)


def _digit_count(a, b):
    total = 0
    while a or b:
        digit = (a + b) % 2
        total += digit
        a, b = (b - a + digit) // 2, -(a - digit + b) // 2
    return total


@lru_cache(maxsize=None)
def _rectangle_sum(a1, a2, b1, b2):
    if a1 > a2 or b1 > b2:
        return 0
    if a2 - a1 <= 2 and b2 - b1 <= 2:
        return sum(_digit_count(a, b)
                   for a in range(a1, a2 + 1) for b in range(b1, b2 + 1))
    total = 0
    for parity_a in (0, 1):
        a_min = a1 + ((parity_a - a1) % 2)
        a_max = a2 - ((a2 - parity_a) % 2)
        if a_min > a_max:
            continue
        count_a = (a_max - a_min) // 2 + 1
        for parity_b in (0, 1):
            b_min = b1 + ((parity_b - b1) % 2)
            b_max = b2 - ((b2 - parity_b) % 2)
            if b_min > b_max:
                continue
            count_b = (b_max - b_min) // 2 + 1
            digit0 = (parity_a + parity_b) % 2
            total += (digit0 + parity_b) * count_a * count_b
            total += _rectangle_sum(
                -(b_max - parity_b) // 2, -(b_min - parity_b) // 2,
                (a_min - digit0 + parity_b) // 2,
                (a_max - digit0 + parity_b) // 2,
            )
    return total


def B(limit):
    return _rectangle_sum(-limit, limit, -limit, limit)


def solve(limit=10 ** 15):
    return B(limit) % 1_000_000_007


if __name__ == "__main__":
    print(solve())
