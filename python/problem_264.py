"""Problem 264: Sum perimeters of lattice triangles with given circumcentre and orthocentre.
Approach: Distinguish one vertex a; writing the other two vertices in terms of
a gives a rational parameter p/q and a scale k.  Vectorised enumeration of
p near sqrt(3)*q and of k, followed by exact integrality checks, finds every
triangle once up to ordering.
Answer: 2816417.1055
"""
from math import sqrt

import numpy as np


def solve():
    limit = 100000
    triangles = set()
    for x in range(-5, 6):
        for y in range(-5, 6):
            if x * x + y * y == 25 and (x, y) not in [(5, 0), (-5, 0)]:
                triangle = frozenset([(5, 0), (x, y), (-x, -y)])
                if len(triangle) == 3:
                    triangles.add(triangle)
    n_max = (limit * limit + 25) // 9
    q_max = 40000
    for offset in range(-30, 31):
        q = np.arange(1, q_max + 1, dtype=np.int64)
        p = np.floor(np.sqrt(3) * q).astype(np.int64) + offset
        mask = (p > 0) & (np.gcd(p, q) == 1)
        q, p = q[mask], p[mask]
        s = p * p + q * q
        delta = p * p - 3 * q * q
        mask = s <= 4 * n_max
        q, p, s, delta = q[mask], p[mask], s[mask], delta[mask]
        mask = np.abs(delta) <= 20 * np.sqrt(s.astype(float)) + 101
        q, p, s, delta = q[mask], p[mask], s[mask], delta[mask]
        k_max = np.minimum(
            4 * n_max // s,
            ((100 + 20 * np.sqrt(s.astype(float))) ** 2
             // (delta.astype(float) ** 2)).astype(np.int64) + 1)
        mask = k_max >= 1
        q, p, s, delta, k_max = (q[mask], p[mask], s[mask], delta[mask],
                                 k_max[mask])
        start = 0
        while start < len(q):
            end = start + 1
            accumulated = int(k_max[start])
            while end < len(q) and accumulated + int(k_max[end]) <= 2_000_000:
                accumulated += int(k_max[end])
                end += 1
            qq, pp = q[start:end], p[start:end]
            ss, dd, kk = s[start:end], delta[start:end], k_max[start:end]
            reps = kk.astype(np.int64)
            p_rep = np.repeat(pp, reps)
            q_rep = np.repeat(qq, reps)
            s_rep = np.repeat(ss, reps)
            d_rep = np.repeat(dd, reps)
            offsets = np.zeros(len(kk), dtype=np.int64)
            offsets[1:] = np.cumsum(reps)[:-1]
            k_rep = (np.arange(accumulated, dtype=np.int64)
                     - np.repeat(offsets, reps) + 1)
            x_num = k_rep * d_rep + 100
            mask = (x_num % 40 == 0) & ((k_rep * s_rep) % 4 == 0)
            if mask.any():
                p_rep, q_rep, k_rep = p_rep[mask], q_rep[mask], k_rep[mask]
                x_num, s_rep = x_num[mask], s_rep[mask]
                x = x_num // 40
                y2 = k_rep * s_rep // 4 - x * x
                mask = y2 >= 0
                if mask.any():
                    p_rep, q_rep = p_rep[mask], q_rep[mask]
                    x, y2 = x[mask], y2[mask]
                    y = np.sqrt(y2.astype(float)).astype(np.int64)
                    for candidate in (y - 1, y, y + 1):
                        good = (candidate >= 0) & (candidate * candidate == y2)
                        for i in np.flatnonzero(good):
                            pp_, qq_ = int(p_rep[i]), int(q_rep[i])
                            xx, yy = int(x[i]), int(candidate[i])
                            for sy in ([yy] if yy == 0 else [yy, -yy]):
                                bx = (5 - xx) * qq_ + pp_ * sy
                                by = -sy * qq_ + pp_ * (5 - xx)
                                cx = (5 - xx) * qq_ - pp_ * sy
                                cy = -sy * qq_ - pp_ * (5 - xx)
                                den = 2 * qq_
                                if bx % den or by % den or cx % den or cy % den:
                                    continue
                                a = (xx, sy)
                                b = (bx // den, by // den)
                                c = (cx // den, cy // den)
                                triangle = frozenset([a, b, c])
                                if len(triangle) < 3:
                                    continue
                                if (a[0] + b[0] + c[0] != 5
                                        or a[1] + b[1] + c[1] != 0):
                                    continue
                                if not (a[0] ** 2 + a[1] ** 2
                                        == b[0] ** 2 + b[1] ** 2
                                        == c[0] ** 2 + c[1] ** 2):
                                    continue
                                triangles.add(triangle)
            start = end
    total = 0.0
    for triangle in triangles:
        points = list(triangle)
        perimeter = sum(
            sqrt((points[i][0] - points[(i + 1) % 3][0]) ** 2
                 + (points[i][1] - points[(i + 1) % 3][1]) ** 2)
            for i in range(3))
        if perimeter <= limit + 1e-9:
            total += perimeter
    return f"{total:.4f}"


if __name__ == "__main__":
    print(solve())
