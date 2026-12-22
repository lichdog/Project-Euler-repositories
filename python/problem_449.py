"""Problem 449: Volume of a 1 mm chocolate coat on an ellipsoid with semi-axes 3, 3, 1, to 8 decimal places.
https://projecteuler.net/problem=449
Approach: Steiner's formula for a parallel body: coat volume = surface area + integral of the support function over the unit sphere + 4*pi/3, with the spheroid area and support integral evaluated in high precision.
"""
from mpmath import mp, mpf, pi, sqrt, quad, sin, cos

mp.dps = 50

def coat_volume(a, b):
    a, b = mpf(a), mpf(b)  # semi-axes (a, a, b)
    # Surface area by revolving the profile ellipse (a sin t, b cos t).
    def area_integrand(t):
        return 2 * pi * a * sin(t) * sqrt((a * cos(t)) ** 2 + (b * sin(t)) ** 2)
    area = quad(area_integrand, [0, pi])
    # Integral over the unit sphere of the support function
    # h(u) = sqrt(a^2 (1 - u^2) + b^2 u^2), u = cos(theta).
    support = 2 * pi * quad(lambda u: sqrt(a ** 2 * (1 - u ** 2) + b ** 2 * u ** 2), [-1, 1])
    return area + support + 4 * pi / 3

def solve():
    return f"{float(coat_volume(3, 1)):.8f}"

if __name__ == "__main__":
    print(solve())
