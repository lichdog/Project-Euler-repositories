"""Problem 613: Probability that an ant at a random point of a 30-40-50
triangle, crawling in a random direction, leaves through the hypotenuse.
https://projecteuler.net/problem=613
Approach: For a fixed point, the favourable directions are exactly those
inside the angle subtended by the hypotenuse, so the probability is the
average subtended angle divided by 2*pi. In coordinates along the
hypotenuse (length 50, altitude 24, foot splitting it 32/18) the integral
over the perpendicular coordinate is elementary, leaving a one-dimensional
integral evaluated to high precision with mpmath.
"""
from mpmath import mp, mpf, atan, log, pi, quad

mp.dps = 50


def probability():
    def height(u):
        # Distance from hypotenuse to the opposite vertex along the
        # perpendicular at position u along the hypotenuse.
        if u <= 32:
            return mpf(3) / 4 * u
        return mpf(4) / 3 * (50 - u)

    def inner(u):
        # Integral over v in [0, h] of atan(u/v) + atan((50-u)/v) dv.
        if u <= 0 or u >= 50:
            return mpf(0)
        h = height(u)
        return (
            h * (atan(u / h) + atan((50 - u) / h))
            + u / 2 * log(h * h + u * u)
            + (50 - u) / 2 * log(h * h + (50 - u) ** 2)
            - u * log(u)
            - (50 - u) * log(50 - u)
        )

    integral = quad(inner, [0, 32, 50])
    area = mpf(30 * 40) / 2
    return integral / (2 * pi * area)


def solve():
    from decimal import Decimal

    value = Decimal(str(probability()))
    return f"{value:.10f}"


if __name__ == "__main__":
    print(solve())
