"""Total area of the curvilinear triangular gaps in a spiral of circles.

https://projecteuler.net/problem=894

Approach: write the similarity taking C_k to C_{k+1} as
multiplication by s*e^{i*theta} with 0<s<1.  Then C_k has
radius s^k and centre at distance d*s^k from the origin, where
d>1 is the centre distance of the unit circle C_0.  Tangency
of C_0 with C_1, C_7 and C_8 gives, for k=1,7,8,
  d^2 (1 + s^{2k} - 2 s^k cos(k*theta)) = (1 + s^k)^2.
Solving (the solution with no overlaps; the other algebraic
solutions make some pair of circles overlap) gives
d=2.4739899467..., s=0.9063314061..., theta=0.8267295394....
By similarity C_i is tangent to C_j exactly when |i-j| is
1, 7 or 8 (for other differences the centre distance exceeds
the sum of radii: this is checked directly for differences
up to 8, and for difference m>=9 it follows from
d(1-s^m) >= 1+s^m).  Hence the bounded faces of the packing
are the curvilinear triangles with index triples
(k,k+1,k+8) and (k,k+7,k+8) for k>=0.  The area of the gap
between three mutually tangent circles of radii a,b,c is the
area of the triangle of centres (sides a+b,b+c,c+a) minus the
three circular sectors.  The two gap types for k=0 have radii
(1,s,s^8) and (1,s^7,s^8); for general k they are scaled by
s^{2k}, so the total green area is (A+B)/(1-s^2).

Answer: 0.7718678168
"""
from mpmath import mp, mpf, findroot, sqrt, acos

mp.dps = 50


def _gap(a, b, c):
    x, y, z = b + c, c + a, a + b
    semi = (x + y + z) / 2
    area = sqrt(semi * (semi - x) * (semi - y) * (semi - z))
    for r, p, q, opp in [(a, a + b, a + c, b + c),
                         (b, b + a, b + c, a + c),
                         (c, c + a, c + b, a + b)]:
        area -= r * r * acos((p * p + q * q - opp * opp) / (2 * p * q)) / 2
    return area


def solve():
    sol = findroot(
        lambda D, S, T: (
            D * D * (1 + S ** 2 - 2 * S * mp.cos(T)) - (1 + S) ** 2,
            D * D * (1 + S ** 14 - 2 * S ** 7 * mp.cos(7 * T)) - (1 + S ** 7) ** 2,
            D * D * (1 + S ** 16 - 2 * S ** 8 * mp.cos(8 * T)) - (1 + S ** 8) ** 2,
        ),
        (mpf("2.474"), mpf("0.9063"), mpf("0.8267")),
        tol=mpf("1e-40"), maxsteps=100,
    )
    d, s, th = sol[0], sol[1], sol[2]
    # tangency for differences 1,7,8; no overlap for others
    for m in range(1, 30):
        dist = d * abs(1 - s ** m * mp.e ** (1j * m * th))
        if m in (1, 7, 8):
            assert abs(dist - (1 + s ** m)) < mpf("1e-35")
        else:
            assert dist > 1 + s ** m
    total = (_gap(mpf(1), s, s ** 8) + _gap(mpf(1), s ** 7, s ** 8)) / (1 - s * s)
    return round(float(total), 10)


if __name__ == "__main__":
    print(f"{solve():.10f}")
