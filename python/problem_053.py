"""Count binomial coefficients C(n, r), n <= 100, exceeding one million.

Approach: evaluate each coefficient exactly with math.comb and count.
Answer: 4075
"""
from math import comb


def solve():
    return sum(1 for n in range(1, 101) for r in range(n + 1)
               if comb(n, r) > 1_000_000)


if __name__ == "__main__":
    print(solve())
