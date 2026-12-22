"""Largest digit sum of a^b for a, b below 100.

Approach: compute every power exactly and sum its decimal digits.
Answer: 972
"""


def solve():
    return max(sum(map(int, str(a ** b)))
               for a in range(1, 100) for b in range(1, 100))


if __name__ == "__main__":
    print(solve())
