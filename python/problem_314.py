"""Problem 314: Maximum enclosed-area to wall-length ratio for a lattice polygon in a 500 by 500 square. https://projecteuler.net/problem=314
Approach: By symmetry the optimum is determined by one corner chain joining the two sides next to a corner.  For a trial ratio lambda, minimising cut-off area plus lambda times chain length minus lambda times the two side distances is a shortest-path problem on lattice points near the corner, solved with Dijkstra over primitive segment vectors; Dinkelbach's method then iterates lambda to the optimum ratio of the resulting polygon.
Answer: 132.52756426
"""
import math
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

def _best_corner(lam, size=200, vec=20):
    """Minimise cut area + lam*chain - lam*(u1+u2) over corner chains.

    Coordinates (x, y) are distances from the two sides meeting at the
    corner; a chain runs from (u1, 0) to (0, u2) with x decreasing and
    y increasing.  Edge costs are made nonnegative with the potential
    -lam*x, so Dijkstra applies.
    """
    width = size + 1
    nodes = width * width
    source, target = nodes, nodes + 1
    rows, cols, data = [], [], []
    u = np.arange(width)
    rows.append(np.full(width, source))
    cols.append(u * width)
    data.append(np.zeros(width))
    rows.append(u)
    cols.append(np.full(width, target))
    data.append(lam * (size - u))
    for a in range(vec + 1):
        for b in range(vec + 1):
            if (a == 0 and b == 0) or math.gcd(a, b) != 1:
                continue
            sx = np.arange(a, width)[:, None]
            sy = np.arange(0, width - b)[None, :]
            rows.append((sx * width + sy).ravel())
            cols.append(((sx - a) * width + (sy + b)).ravel())
            # Segment cost 0.5*(x*b + a*y) + lam*|(a,b)|, reduced by lam*a.
            data.append((0.5 * (sx * b + a * sy)
                         + lam * (math.hypot(a, b) - a)).ravel())
    graph = csr_matrix(
        (np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))),
        shape=(nodes + 2, nodes + 2),
    )
    dist, pred = dijkstra(graph, directed=True, indices=source,
                           return_predecessors=True)
    path = []
    cur = target
    while cur != source:
        path.append(cur)
        cur = pred[cur]
    points = [(p // width, p % width) for p in reversed(path[1:])]
    return dist[target] - lam * size, points

def solve():
    lam = 132.5
    for _ in range(10):
        _, points = _best_corner(lam)
        # Trim any run along a side at the end of the chain; it does not
        # change the polygon.
        while len(points) > 1 and points[-1][0] == 0 and points[-2][0] == 0:
            points.pop()
        cut = 0.0
        chain = 0.0
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            cut += 0.5 * (x1 * y2 - x2 * y1)
            chain += math.hypot(x2 - x1, y2 - y1)
        u1, u2 = points[0][0], points[-1][1]
        area = 250000 - 4 * cut
        perimeter = 4 * chain + 2000 - 4 * (u1 + u2)
        new_lam = area / perimeter
        if abs(new_lam - lam) < 1e-13:
            lam = new_lam
            break
        lam = new_lam
    return f"{lam:.8f}"

if __name__ == "__main__":
    print(solve())
