"""Add the decimal digits of 100 factorial.

Approach: Compute the exact factorial, then sum its decimal digits.
Answer: 648
"""
from math import factorial

def solve():
    return sum(int(ch) for ch in str(factorial(100)))


if __name__ == "__main__":
    print(solve())
