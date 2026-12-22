"""Problem 45: Find the next number after 40755 that is triangular, pentagonal and hexagonal.
Approach: Every hexagonal number is triangular, so scan hexagonals and test pentagonally via the inverse quadratic.
Answer: 1533776805
"""
from math import isqrt

def is_pentagonal(x):
    disc = 24 * x + 1
    root = isqrt(disc)
    return root * root == disc and (root + 1) % 6 == 0

def solve():
    n = 144
    while True:
        h = n * (2 * n - 1)
        if is_pentagonal(h):
            return h
        n += 1

if __name__ == "__main__":
    print(solve())
