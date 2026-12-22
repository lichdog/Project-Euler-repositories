"""Problem 280: Expected number of steps for an ant to carry five seeds from the bottom row of a 5x5 grid to the top row.
Approach: A phase is fixed by which bottom seeds remain and which top squares are filled; within a phase the expected remaining steps satisfy a 25x25 linear system, solved phase by phase from the end.
Answer: 430.088247
"""
import numpy as np

def solve():
    n = 5
    cells = n * n
    neigh = []
    for y in range(n):
        for x in range(n):
            nb = []
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                xx, yy = x + dx, y + dy
                if 0 <= xx < n and 0 <= yy < n:
                    nb.append(yy * n + xx)
            neigh.append(nb)
    memo = {}
    def phase(bottom, top):
        key = (bottom, top)
        if key in memo:
            return memo[key]
        if bottom == 0 and top == (1 << n) - 1:
            res = np.zeros(cells)
            memo[key] = res
            return res
        carrying = bin(bottom).count("1") + bin(top).count("1") < n
        a = np.zeros((cells, cells))
        rhs = np.ones(cells)
        for cell in range(cells):
            a[cell, cell] = 1.0
            w = 1.0 / len(neigh[cell])
            for nb in neigh[cell]:
                x, y = nb % n, nb // n
                nb_bottom, nb_top, trigger = bottom, top, False
                if not carrying and y == 0 and (bottom >> x) & 1:
                    nb_bottom, trigger = bottom ^ (1 << x), True
                elif carrying and y == n - 1 and not (top >> x) & 1:
                    nb_top, trigger = top | (1 << x), True
                if trigger:
                    rhs[cell] += w * phase(nb_bottom, nb_top)[nb]
                else:
                    a[cell, nb] -= w
        res = np.linalg.solve(a, rhs)
        memo[key] = res
        return res
    center = (n // 2) * n + n // 2
    return f"{phase((1 << n) - 1, 0)[center]:.6f}"

if __name__ == "__main__":
    print(solve())
