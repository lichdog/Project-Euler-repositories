"""Problem 184: Count triangles with lattice-point vertices strictly inside the circle of radius 105 that contain the origin in their interior.
Approach: Group points by primitive direction and sweep angles to count, for each point, the points in the open semicircle ahead of it. Subtract from all triples those lying in a semicircle, those with an antipodal pair, those collinear with the origin, and the uncounted same-ray triples.
Answer: 1725323624056
"""
import math
from collections import Counter

def solve():
    radius = 105
    dirs = Counter()
    n = 0
    for x in range(-radius + 1, radius):
        for y in range(-radius + 1, radius):
            if (x or y) and x * x + y * y < radius * radius:
                n += 1
                g = math.gcd(x, y)
                dirs[(x // g, y // g)] += 1
    items = sorted(dirs.items(), key=lambda kv: math.atan2(kv[0][1], kv[0][0]))
    count_dirs = len(items)
    ang = [math.atan2(d[1], d[0]) for d, _ in items]
    cnt = [c for _, c in items]
    ang2 = ang + [a + 2 * math.pi for a in ang]
    pref = [0]
    for c in cnt + cnt:
        pref.append(pref[-1] + c)
    semicircle = 0
    ahead = {}
    j = 0
    for i in range(count_dirs):
        if j < i + 1:
            j = i + 1
        while ang2[j] - ang2[i] < math.pi - 1e-12:
            j += 1
        m = pref[j] - pref[i + 1]
        ahead[items[i][0]] = m
        semicircle += cnt[i] * m * (m - 1) // 2
    lines = Counter()
    for (dx, dy), c in dirs.items():
        if dx < 0 or (dx == 0 and dy < 0):
            dx, dy = -dx, -dy
        lines[(dx, dy)] += c
    collinear = sum(c * (c - 1) * (c - 2) // 6 for c in lines.values())
    antipodal = sum(
        dirs.get((dx, dy), 0) * dirs.get((-dx, -dy), 0) * (n - c)
        for (dx, dy), c in lines.items()
    )
    same_ray = sum(
        c * (c - 1) // 2 * ahead.get((-d[0], -d[1]), 0) for d, c in dirs.items()
    )
    return n * (n - 1) * (n - 2) // 6 - semicircle - antipodal - collinear - same_ray
if __name__ == "__main__":
    print(solve())
