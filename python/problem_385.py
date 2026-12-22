"""Problem 385: Sum of areas of integer triangles, vertices bounded by 10^9, whose Steiner inellipse has foci (+/-sqrt(13), 0).
https://projecteuler.net/problem=385
Approach: The inellipse centre is the centroid, so the vertices z1,z2,z3
(Gaussian integers) sum to zero, and the focal condition is
z1^2+z2^2+z3^2 = 78, i.e. p^2 + 3q^2 = 156 for p = 2z1+z2, q = z2.
The map (p,q) -> (2p-3iq, ip+2q) preserves this equation and generates
all large solutions from bounded seeds: shifting by its powers brings
|p|,|q| into a fixed small box, which is searched directly.  Triangles
found from every seed and every shift are deduplicated.
"""


def _seeds():
    """All (p, q) Gaussian integers with p^2+3q^2=156 and |p|,|q| small.

    Writing p=a+bi, q=c+di, q^2=(156-p^2)/3 determines c^2 and d^2 from
    the real part and modulus of the right-hand side.  The box |a|,|b|<=40
    contains a representative of every orbit under the generating map:
    shifting by its powers multiplies one factor of
    (p+sqrt(-3)q)(p-sqrt(-3)q)=156 by 2+sqrt(3) and the other by
    2-sqrt(3), so a representative has both factors bounded by about 24,
    giving |p| < 30 and |q| < 18.
    """
    import math

    sols = []
    for a in range(-40, 41):
        for b in range(-40, 41):
            # w = q^2 = (156 - (a+bi)^2)/3
            re_num = 156 - (a * a - b * b)
            im_num = -2 * a * b
            if re_num % 3 or im_num % 3:
                continue
            re, im = re_num // 3, im_num // 3
            mod = math.isqrt(re * re + im * im)
            if mod * mod != re * re + im * im:
                continue
            c2 = (mod + re) // 2
            d2 = (mod - re) // 2
            c = math.isqrt(c2)
            d = math.isqrt(d2)
            if c * c != c2 or d * d != d2:
                continue
            for cc in {c, -c}:
                for dd in {d, -d}:
                    if 2 * cc * dd == im:
                        sols.append((a, b, cc, dd))
    return sols


def _triangles(n):
    tris = set()
    for a, b, c, d in _seeds():
        # p = a+bi, q = c+di; parity: p and q same parity in each
        # coordinate so that z1=(p-q)/2 and z3=-(p+q)/2 are Gaussian.
        if (a - c) % 2 or (b - d) % 2:
            continue
        # Apply the generating map and its inverse repeatedly.
        states = [(a, b, c, d)]
        # Forward: (p,q) -> (2p-3iq, ip+2q)
        # p' = 2(a+bi)-3i(c+di) = (2a+3d) + (2b-3c)i
        # q' = i(a+bi)+2(c+di) = (2c-b) + (a+2d)i
        cur = (a, b, c, d)
        for _ in range(40):
            aa, bb, cc, dd = cur
            cur = (2 * aa + 3 * dd, 2 * bb - 3 * cc, 2 * cc - bb, aa + 2 * dd)
            states.append(cur)
            if max(abs(cur[0]), abs(cur[1]), abs(cur[2]), abs(cur[3])) > 4 * n + 100:
                break
        # Inverse: (p,q) -> (2p+3iq, -ip+2q)
        cur = (a, b, c, d)
        for _ in range(40):
            aa, bb, cc, dd = cur
            cur = (2 * aa - 3 * dd, 2 * bb + 3 * cc, 2 * cc + bb, -aa + 2 * dd)
            states.append(cur)
            if max(abs(cur[0]), abs(cur[1]), abs(cur[2]), abs(cur[3])) > 4 * n + 100:
                break
        for aa, bb, cc, dd in states:
            if (aa - cc) % 2 or (bb - dd) % 2:
                continue
            z1 = ((aa - cc) // 2, (bb - dd) // 2)
            z2 = (cc, dd)
            z3 = (-(aa + cc) // 2, -(bb + dd) // 2)
            verts = (z1, z2, z3)
            if all(abs(x) <= n and abs(y) <= n for x, y in verts):
                tris.add(tuple(sorted(verts)))
    return tris


def _area_sum(n):
    total2 = 0
    for (x1, y1), (x2, y2), (x3, y3) in _triangles(n):
        total2 += abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1))
    assert total2 % 2 == 0
    return total2 // 2


def solve():
    return _area_sum(10 ** 9)


if __name__ == "__main__":
    print(solve())
