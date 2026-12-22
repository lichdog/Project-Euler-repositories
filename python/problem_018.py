"""Find the best top-to-bottom total through the given fifteen-row number triangle.

Approach: Read the triangle from data/ and fold it upward, keeping the better child at each cell.
Answer: 1074
"""
from pathlib import Path

def data_path(name):
    here = Path(__file__).resolve().parent
    for cand in (here / "data" / name, Path.cwd() / "data" / name, here.parent / "data" / name):
        if cand.exists():
            return cand
    return here / "data" / name

def solve():
    rows = [[int(x) for x in line.split()]
            for line in data_path("0018_triangle.txt").read_text().splitlines() if line.strip()]
    best = rows[-1][:]
    for row in reversed(rows[:-1]):
        best = [value + max(best[i], best[i + 1]) for i, value in enumerate(row)]
    return best[0]


if __name__ == "__main__":
    print(solve())
