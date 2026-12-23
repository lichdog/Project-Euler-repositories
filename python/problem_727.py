"""
Project Euler 727: Triangle of Circular Arcs
https://projecteuler.net/problem=727

Average, over coprime integer radius triples up to 100, the distance
between the circumcentre of the three tangency points of mutually
tangent circles and the centre of the small circle tangent to all three.

Approach: place the three centres in coordinates from their pairwise
distances, locate the tangency points, and solve two-by-two linear
systems for the circumcentre and for the Soddy-circle centre (whose
radius comes from Descartes' circle theorem).  Average over all
admissible triples.

Answer: 3.64039141
"""

from math import gcd, sqrt


def centre_distance(a: int, b: int, c: int) -> float:
    # Centres A, B, C with |AB| = a+b, |AC| = a+c, |BC| = b+c.
    ax, ay = 0.0, 0.0
    bx, by = float(a + b), 0.0
    cx = ((a + c) ** 2 - (b + c) ** 2 + (a + b) ** 2) / (2 * (a + b))
    cy = sqrt(max(0.0, (a + c) ** 2 - cx * cx))

    # Tangency points on AB, AC and BC.
    p = (float(a), 0.0)
    q = (ax + a * (cx - ax) / (a + c), ay + a * (cy - ay) / (a + c))
    r = (bx + b * (cx - bx) / (b + c), by + b * (cy - by) / (b + c))

    def circumcentre(p, q, r):
        # Solve 2(q-p).x = |q|^2-|p|^2 and 2(r-p).x = |r|^2-|p|^2.
        a11, a12 = 2 * (q[0] - p[0]), 2 * (q[1] - p[1])
        a21, a22 = 2 * (r[0] - p[0]), 2 * (r[1] - p[1])
        b1 = q[0] ** 2 + q[1] ** 2 - p[0] ** 2 - p[1] ** 2
        b2 = r[0] ** 2 + r[1] ** 2 - p[0] ** 2 - p[1] ** 2
        det = a11 * a22 - a12 * a21
        return ((b1 * a22 - b2 * a12) / det, (a11 * b2 - a21 * b1) / det)

    d = circumcentre(p, q, r)

    # Inner Soddy circle: curvature from Descartes' theorem.
    ka, kb, kc = 1 / a, 1 / b, 1 / c
    ke = ka + kb + kc + 2 * sqrt(ka * kb + kb * kc + kc * ka)
    re = 1 / ke

    # E is at distance a+re from A, b+re from B, c+re from C.
    # Subtracting the squared-distance equations gives linear equations.
    a11, a12 = 2 * (bx - ax), 2 * (by - ay)
    a21, a22 = 2 * (cx - ax), 2 * (cy - ay)
    b1 = (a + re) ** 2 - (b + re) ** 2 + bx ** 2 + by ** 2 - ax ** 2 - ay ** 2
    b2 = (a + re) ** 2 - (c + re) ** 2 + cx ** 2 + cy ** 2 - ax ** 2 - ay ** 2
    det = a11 * a22 - a12 * a21
    ex = (b1 * a22 - b2 * a12) / det
    ey = (a11 * b2 - a21 * b1) / det

    return sqrt((d[0] - ex) ** 2 + (d[1] - ey) ** 2)


def solve() -> str:
    total = 0.0
    count = 0
    for a in range(1, 101):
        for b in range(a + 1, 101):
            for c in range(b + 1, 101):
                if gcd(gcd(a, b), c) == 1:
                    total += centre_distance(a, b, c)
                    count += 1
    answer = f"{total / count:.8f}"
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
