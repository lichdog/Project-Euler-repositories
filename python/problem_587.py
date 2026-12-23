"""Problem 587: Least number of circles for which the concave corner triangle is under 0.1% of the L-section.
https://projecteuler.net/problem=587
Approach: Only the bottom-left corner matters. In the unit square there, the
L-section has area 1-pi/4 and the orange region is bounded by the bottom edge,
the diagonal of slope 1/n up to its first meeting with the circle, and the
circular arc back to the bottom edge. Its area is a triangle plus the area
under that arc, both in closed form; the ratio decreases with n, so binary
search finds the threshold.
"""
import math


def ratio(n):
    # First intersection of y = x/n with (x-1)^2 + (y-1)^2 = 1.
    # Quadratic: (1+1/n^2)x^2 - (2+2/n)x + 1 = 0, smaller root.
    a = 1 + 1 / (n * n)
    b = -(2 + 2 / n)
    x = (-b - math.sqrt(b * b - 4 * a)) / (2 * a)
    area = x * x / (2 * n)
    # Integral from x to 1 of 1 - sqrt(1-(t-1)^2) dt, with u = t-1.
    def antiderivative(u):
        return u - 0.5 * (u * math.sqrt(max(0.0, 1 - u * u)) + math.asin(u))

    area += antiderivative(0.0) - antiderivative(x - 1)
    return area / (1 - math.pi / 4)


def solve():
    lo, hi = 1, 1
    while ratio(hi) >= 0.001:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if ratio(mid) < 0.001:
            hi = mid
        else:
            lo = mid + 1
    return lo


if __name__ == "__main__":
    print(solve())
