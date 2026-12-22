"""Problem 105: Sum the given sets that are special sum sets.
Approach: A set is special when all subset sums are distinct and the smallest m+1 elements outsum the largest m for every m.
Answer: 73702
"""
from pathlib import Path


def is_special(values):
    values = sorted(values)
    n = len(values)
    for m in range(1, n):
        if sum(values[:m + 1]) <= sum(values[n - m:]):
            return False
    seen = {0}
    for value in values:
        new_sums = [value + s for s in seen]
        if len(set(new_sums)) != len(new_sums) or seen.intersection(new_sums):
            return False
        seen.update(new_sums)
    return True


def solve():
    path = Path(__file__).resolve().parent / "data" / "0105_sets.txt"
    total = 0
    for line in path.read_text().splitlines():
        if line.strip():
            values = list(map(int, line.split(",")))
            if is_special(values):
                total += sum(values)
    return total


if __name__ == "__main__":
    print(solve())
