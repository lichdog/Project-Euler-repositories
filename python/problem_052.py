"""Smallest integer whose first six multiples are digit permutations.

Approach: scan upward, comparing sorted digit strings of x, 2x, ..., 6x.
Answer: 142857
"""


def solve():
    x = 1
    while True:
        digits = sorted(str(x))
        if all(sorted(str(k * x)) == digits for k in range(2, 7)):
            return x
        x += 1


if __name__ == "__main__":
    print(solve())
