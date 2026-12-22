"""Smallest cube for which exactly five permutations of its digits are cubes.

Approach: group cubes by their sorted-digit signature one digit-length at a
time (permutations share a length), then report the smallest member of any
group of exactly five in the first length that has one.
Answer: 127035954683
"""
from collections import defaultdict


def solve():
    n = 1
    while True:
        groups = defaultdict(list)
        length = len(str(n ** 3))
        while len(str(n ** 3)) == length:
            cube = n ** 3
            groups["".join(sorted(str(cube)))].append(cube)
            n += 1
        winners = [min(v) for v in groups.values() if len(v) == 5]
        if winners:
            return min(winners)


if __name__ == "__main__":
    print(solve())
