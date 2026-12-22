"""Problem 431: Sum of delivery offsets giving a square wasted volume in a radius-6 silo at 40 degrees repose.
https://projecteuler.net/problem=431
Approach: The wasted volume is tan(alpha) times the integral of distance from the delivery point over the circular top; in polar coordinates about that point this is a smooth periodic angular integral, evaluated by the trapezoid rule in extended precision, and each square volume in range is inverted by bisection.
"""
import math
import numpy as np

def wasted(x, radius, alpha_deg, points=2048):
    if x == radius:
        integral = 32.0 * radius ** 3 / 9.0
    else:
        phi = np.linspace(0.0, 2.0 * np.pi, points, endpoint=False, dtype=np.longdouble)
        s = -x * np.cos(phi) + np.sqrt(np.longdouble(radius) ** 2 - (x * np.sin(phi)) ** 2)
        integral = float(np.sum(s ** 3) / 3.0 * (2.0 * np.pi / points))
    return math.tan(math.radians(alpha_deg)) * integral

def solve():
    radius, alpha = 6.0, 40.0
    v_lo = wasted(0.0, radius, alpha)
    v_hi = wasted(radius, radius, alpha)
    total = 0.0
    k = int(math.sqrt(v_lo)) + 1
    while k * k <= v_hi:
        lo, hi = 0.0, radius
        for _ in range(80):
            mid = (lo + hi) / 2.0
            if wasted(mid, radius, alpha) < k * k:
                lo = mid
            else:
                hi = mid
        total += (lo + hi) / 2.0
        k += 1
    return f"{total:.9f}"

if __name__ == "__main__":
    print(solve())
