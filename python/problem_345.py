"""Problem 345: Maximum sum of matrix entries with no two in the same row or column.
https://projecteuler.net/problem=345
Approach: Hungarian algorithm for the assignment problem on the 15x15 matrix in the data file.
"""
from pathlib import Path


def assignment_max(matrix):
    n = len(matrix)
    m = len(matrix[0])
    # Convert to minimisation with nonnegative costs.
    top = max(max(row) for row in matrix)
    cost = [[0] * (m + 1)]
    for row in matrix:
        cost.append([0] + [top - value for value in row])
    u = [0] * (n + 1)
    v = [0] * (m + 1)
    p = [0] * (m + 1)   # p[j] = row assigned to column j
    way = [0] * (m + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [float("inf")] * (m + 1)
        used = [False] * (m + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = float("inf")
            j1 = 0
            for j in range(1, m + 1):
                if used[j]:
                    continue
                cur = cost[i0][j] - u[i0] - v[j]
                if cur < minv[j]:
                    minv[j] = cur
                    way[j] = j0
                if minv[j] < delta:
                    delta = minv[j]
                    j1 = j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    total_cost = -v[0]
    return n * top - total_cost


def solve():
    path = Path(__file__).resolve().parent / "data" / "0345_matrix.txt"
    matrix = [[int(x) for x in line.split()] for line in path.read_text().splitlines() if line.strip()]
    return assignment_max(matrix)


if __name__ == "__main__":
    print(solve())
