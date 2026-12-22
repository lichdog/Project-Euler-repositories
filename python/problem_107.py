"""Problem 107: Find the greatest saving from removing redundant edges of the given network while keeping it connected.
Approach: Kruskal's algorithm gives the minimum spanning tree; the saving is the total edge weight minus the tree weight.
Answer: 259679
"""
from pathlib import Path


def solve():
    path = Path(__file__).resolve().parent / "data" / "0107_network.txt"
    rows = [line.split(",") for line in path.read_text().splitlines() if line.strip()]
    n = len(rows)
    edges = []
    total = 0
    for i in range(n):
        for j in range(i + 1, n):
            if rows[i][j] != "-":
                weight = int(rows[i][j])
                edges.append((weight, i, j))
                total += weight
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tree_weight = 0
    for weight, i, j in sorted(edges):
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj
            tree_weight += weight
    return total - tree_weight


if __name__ == "__main__":
    print(solve())
