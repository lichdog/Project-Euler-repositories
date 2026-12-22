"""Problem 83: Find the cheapest corner-to-corner matrix path moving in four directions.
Approach: Dijkstra's algorithm over grid cells weighted by cell values.
Answer: 425185
"""
from heapq import heappop, heappush
from pathlib import Path
def solve():
    path = Path(__file__).resolve().parent / "data" / "0083_matrix.txt"
    grid = [[int(x) for x in line.split(",")] for line in path.read_text().splitlines() if line.strip()]
    rows, cols = len(grid), len(grid[0])
    dist = [[10**18] * cols for _ in range(rows)]
    dist[0][0] = grid[0][0]
    heap = [(dist[0][0], 0, 0)]
    while heap:
        d, i, j = heappop(heap)
        if d != dist[i][j]:
            continue
        if (i, j) == (rows - 1, cols - 1):
            return d
        for ni, nj in ((i-1, j), (i+1, j), (i, j-1), (i, j+1)):
            if 0 <= ni < rows and 0 <= nj < cols and d + grid[ni][nj] < dist[ni][nj]:
                dist[ni][nj] = d + grid[ni][nj]
                heappush(heap, (dist[ni][nj], ni, nj))
if __name__ == "__main__":
    print(solve())
