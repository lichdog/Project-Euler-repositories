"""Find the smallest positive number divisible by every integer from 1 to 20.

Approach: Fold the range together with the least-common-multiple operation.
Answer: 232792560
"""
from math import lcm

def solve():
    result = 1
    for n in range(2, 21):
        result = lcm(result, n)
    return result


if __name__ == "__main__":
    print(solve())
