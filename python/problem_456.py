"""Problem 456: Count triangles formed by the first two million generated points that strictly contain the origin.
https://projecteuler.net/problem=456
Approach: Group points by their reduced direction from the origin.  For a direction d, let K(d) be the number of points in the open semicircle counterclockwise from d; a two-pointer sweep over the sorted directions gives every K(d).  Subtracting, from all triples, the triples counted by sum_d c(d)*C(K(d),2) removes every non-containing triple with no two points collinear with the origin, and the remaining collinear cases (an opposite pair, three collinear points, and an uncounted same-ray pair) are subtracted directly from the direction counts.
Answer: {ans}
"""
import math
from collections import Counter

def solve(n=2000000):
    counts = Counter()
    x = y = 1
    total = 0
    for _ in range(n):
        x = x * 1248 % 32323
        y = y * 8421 % 30103
        px = x - 16161
        py = y - 15051
        if px or py:
            g = math.gcd(px, py)
            counts[(px // g, py // g)] += 1
            total += 1
    directions = sorted(counts, key=lambda d: math.atan2(d[1], d[0]))
    cs = [counts[d] for d in directions]
    m = len(directions)
    directions2 = directions + directions
    prefix = [0] * (2 * m + 1)
    for i, c in enumerate(cs + cs):
        prefix[i + 1] = prefix[i] + c
    counted = 0
    same_ray_uncounted = 0
    j = 0
    for i in range(m):
        if j < i + 1:
            j = i + 1
        dx, dy = directions[i]
        while j < i + m and dx * directions2[j][1] - dy * directions2[j][0] > 0:
            j += 1
        k = prefix[j] - prefix[i + 1]
        counted += cs[i] * k * (k - 1) // 2
        same_ray_uncounted += cs[i] * (cs[i] - 1) // 2 * k
    opposite = 0
    collinear = 0
    seen = set()
    for d, c in counts.items():
        if d in seen:
            continue
        opp = (-d[0], -d[1])
        co = counts.get(opp, 0)
        seen.add(d)
        seen.add(opp)
        t = c + co
        opposite += c * co * (total - t)
        collinear += t * (t - 1) * (t - 2) // 6
    return (total * (total - 1) * (total - 2) // 6
            - counted - opposite - collinear - same_ray_uncounted)

if __name__ == "__main__":
    print(solve())
