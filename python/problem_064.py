"""Count square roots of non-square integers up to 10000 whose continued
fraction period is odd.

Approach: run the standard (m, d, a) recurrence for each root until the
partial quotient reaches twice the integer part, which ends the period.
Answer: 1322
"""
from math import isqrt


def period_length(n):
    a0 = isqrt(n)
    if a0 * a0 == n:
        return 0
    m, d, a = 0, 1, a0
    length = 0
    while True:
        m = d * a - m
        d = (n - m * m) // d
        a = (a0 + m) // d
        length += 1
        if a == 2 * a0:
            return length


def solve():
    return sum(1 for n in range(2, 10_001) if period_length(n) % 2 == 1)


if __name__ == "__main__":
    print(solve())
