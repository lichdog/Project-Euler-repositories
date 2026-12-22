"""Problem 82: Find the cheapest left-to-right matrix path moving up, down, or right.
Approach: Dijkstra from a virtual source joined to every cell in the first column.
Answer: 260324
"""
from heapq import heappop, heappush
from pathlib import Path
def solve():
    path = Path(__file__).resolve().parent / "data" / "0082_matrix.txt"
    grid = [[int(x) for x in line.split(",")] for line in path.read_text().splitlines() if line.strip()]
    rows, cols = len(grid), len(grid[0])
    dist = [[10**18] * cols for _ in range(rows)]
    heap = []
    for i in range(rows):
        dist[i][0] = grid[i][0]
        heappush(heap, (dist[i][0], i, 0))
    while heap:
        d, i, j = heappop(heap)
        if d != dist[i][j]:
            continue
        if j == cols - 1:
            return d
        for ni, nj in ((i-1, j), (i+1, j), (i, j+1)):
            if 0 <= ni < rows and nj < cols and d + grid[ni][nj] < dist[ni][nj]:
                dist[ni][nj] = d + grid[ni][nj]
                heappush(heap, (dist[ni][nj], ni, nj))
if __name__ == "__main__":
    print(solve())
