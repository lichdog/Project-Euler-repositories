"""Problem 163: Count all triangles in a size-36 equilateral triangle subdivided into unit triangles with their medians drawn.
Approach: Enumerate triples of drawn lines from the six direction families, keeping those whose three sides lie on drawn segments inside the big triangle.
Answer: 343047
"""
from itertools import combinations
def solve():
    n = 36
    families = [
        [(0, 1, k, [(0.0, float(n - k))]) for k in range(n + 1)],
        [(1, 0, k, [(0.0, float(n - k))]) for k in range(n + 1)],
        [(1, 1, k, [(0.0, float(k))]) for k in range(n + 1)],
    ]
    segments = {}
    cells = []
    for i in range(n):
        for j in range(n - i):
            cells.append([(i, j), (i + 1, j), (i, j + 1)])
            if i + j < n - 1:
                cells.append([(i + 1, j), (i, j + 1), (i + 1, j + 1)])
    for cell in cells:
        for index, vertex in enumerate(cell):
            others = [cell[t] for t in range(3) if t != index]
            mx = (others[0][0] + others[1][0]) / 2
            my = (others[0][1] + others[1][1]) / 2
            x, y = vertex
            if abs((2 * mx + my) - (2 * x + y)) < 1e-9:
                family, const = 3, 2 * x + y
            elif abs((mx + 2 * my) - (x + 2 * y)) < 1e-9:
                family, const = 4, x + 2 * y
            else:
                family, const = 5, x - y
            segments.setdefault((family, const), []).append((min(x, mx), max(x, mx)))
    equations = {3: (2, 1), 4: (1, 2), 5: (1, -1)}
    for family in (3, 4, 5):
        lines = []
        for (fam, const), intervals in sorted(segments.items()):
            if fam != family:
                continue
            merged = []
            for lo, hi in sorted(intervals):
                if merged and lo <= merged[-1][1] + 1e-9:
                    merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
                else:
                    merged.append((lo, hi))
            alpha, beta = equations[family]
            lines.append((alpha, beta, const, merged))
        families.append(lines)
    def intersect(line1, line2):
        a1, b1, c1, _ = line1
        a2, b2, c2, _ = line2
        det = a1 * b2 - a2 * b1
        return (c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det
    def inside(point):
        return point[0] >= -1e-9 and point[1] >= -1e-9 and point[0] + point[1] <= n + 1e-9
    def covered(line, p, q):
        index = 1 if line[1] == 0 else 0
        lo, hi = min(p[index], q[index]), max(p[index], q[index])
        return any(u <= lo + 1e-9 and hi <= v + 1e-9 for u, v in line[3])
    total = 0
    for family_indices in combinations(range(6), 3):
        chosen = [families[i] for i in family_indices]
        for line1 in chosen[0]:
            for line2 in chosen[1]:
                p12 = intersect(line1, line2)
                if not inside(p12):
                    continue
                for line3 in chosen[2]:
                    p13 = intersect(line1, line3)
                    p23 = intersect(line2, line3)
                    if not inside(p13) or not inside(p23):
                        continue
                    area = abs((p13[0] - p12[0]) * (p23[1] - p12[1])
                               - (p23[0] - p12[0]) * (p13[1] - p12[1]))
                    if area < 1e-9:
                        continue
                    if covered(line1, p12, p13) and covered(line2, p12, p23) and covered(line3, p13, p23):
                        total += 1
    return total
if __name__ == "__main__":
    print(solve())
