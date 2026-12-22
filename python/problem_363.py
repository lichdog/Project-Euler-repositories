"""Problem 363: Percentage length error of a cubic Bezier quarter-circle approximation.
https://projecteuler.net/problem=363
Approach: The enclosed area is a quadratic polynomial in the control-point
parameter v, giving v exactly from the area condition; the arc length is
then integrated in high precision.
"""
from fractions import Fraction

from decimal import Decimal, ROUND_HALF_UP

from mpmath import mp, mpf, nstr, pi, quad, sqrt

mp.dps = 50


def _area_coefficients():
    # Area for general v, as a quadratic, found by exact polynomial
    # integration at v = 0, 1, 2 and interpolation.
    areas = []
    for v in (Fraction(0), Fraction(1), Fraction(2)):
        # Bezier coordinates as polynomials in t (coefficients low to high).
        # x = (1-t)^3 + 3(1-t)^2 t + 3v(1-t)t^2
        # y = 3v(1-t)^2 t + 3(1-t)t^2 + t^3
        x = [Fraction(1), Fraction(0), Fraction(3) * v - 3, 2 - 3 * v]
        y = [Fraction(0), 3 * v, 3 - 6 * v, 3 * v - 2]
        dx = [x[i] * i for i in range(1, 4)]
        dy = [y[i] * i for i in range(1, 4)]

        def mul(a, b):
            out = [Fraction(0)] * (len(a) + len(b) - 1)
            for i, av in enumerate(a):
                for j, bv in enumerate(b):
                    out[i + j] += av * bv
            return out

        integrand = [a - b for a, b in zip(mul(x, dy) + [Fraction(0)] * 2,
                                           mul(y, dx) + [Fraction(0)] * 2)]
        area = sum(c / (i + 1) for i, c in enumerate(integrand)) / 2
        areas.append(area)
    # Quadratic through (0, areas[0]), (1, areas[1]), (2, areas[2]).
    c = areas[0]
    a = (areas[2] - 2 * areas[1] + areas[0]) / 2
    b = areas[1] - areas[0] - a
    return a, b, c


def solve():
    a, b, c = [mpf(x.numerator) / x.denominator for x in _area_coefficients()]
    # a v^2 + b v + c = pi/4, take the positive root.
    v = (-b + sqrt(b * b - 4 * a * (c - pi / 4))) / (2 * a)

    def speed(t):
        # Derivatives of the Bezier coordinates.
        dx = -3 * (1 - t) ** 2 + 3 * (1 - t) * (1 - 3 * t) + 3 * v * t * (2 - 3 * t)
        dy = 3 * v * (1 - t) * (1 - 3 * t) + 3 * t * (2 - 3 * t) + 3 * t ** 2
        return sqrt(dx * dx + dy * dy)

    length = quad(speed, [0, 1])
    percent = 100 * (length - pi / 2) / (pi / 2)
    return str(Decimal(nstr(percent, 50)).quantize(Decimal("0.0000000001"), rounding=ROUND_HALF_UP))


if __name__ == "__main__":
    print(solve())
