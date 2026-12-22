"""Find the greatest product of four neighbouring cells in a line in the given 20 by 20 grid.

Approach: Read the grid from data/ and check the four line directions from every cell.
Answer: 70600674
"""
from pathlib import Path

def data_path(name):
    here = Path(__file__).resolve().parent
    for cand in (here / "data" / name, Path.cwd() / "data" / name, here.parent / "data" / name):
        if cand.exists():
            return cand
    return here / "data" / name

def solve():
    grid = [[int(x) for x in line.split()]
            for line in data_path("0011_grid.txt").read_text().splitlines() if line.strip()]
    rows, cols, best = len(grid), len(grid[0]), 0
    for r in range(rows):
        for c in range(cols):
            for dr, dc in ((0, 1), (1, 0), (1, 1), (1, -1)):
                end_r, end_c = r + 3 * dr, c + 3 * dc
                if 0 <= end_r < rows and 0 <= end_c < cols:
                    product = 1
                    for k in range(4):
                        product *= grid[r + k * dr][c + k * dc]
                    best = max(best, product)
    return best


if __name__ == "__main__":
    print(solve())
