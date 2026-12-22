"""Problem 81: Find the cheapest path through an 80x80 matrix moving only right or down.
Approach: Dynamic programming accumulating the cheaper of the top and left predecessors.
Answer: 427337
"""
from pathlib import Path
def solve():
    path = Path(__file__).resolve().parent / "data" / "0081_matrix.txt"
    grid = [[int(x) for x in line.split(",")] for line in path.read_text().splitlines() if line.strip()]
    cost = [row[:] for row in grid]
    for i, row in enumerate(grid):
        for j in range(len(row)):
            if i or j:
                cost[i][j] += min(cost[i-1][j] if i else 10**18, cost[i][j-1] if j else 10**18)
    return cost[-1][-1]
if __name__ == "__main__":
    print(solve())
