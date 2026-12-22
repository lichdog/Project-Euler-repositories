"""Maximum total of a top-to-bottom path through the 100-row triangle.

Approach: dynamic programming from the bottom row up, replacing each entry
by itself plus the better of the two entries below it.
Answer: 7273
"""
from pathlib import Path


def solve():
    path = Path(__file__).resolve().parent / "data" / "0067_triangle.txt"
    rows = [[int(x) for x in line.split()]
            for line in path.read_text().splitlines() if line.split()]
    for i in range(len(rows) - 2, -1, -1):
        for j in range(len(rows[i])):
            rows[i][j] += max(rows[i + 1][j], rows[i + 1][j + 1])
    return rows[0][0]


if __name__ == "__main__":
    print(solve())
