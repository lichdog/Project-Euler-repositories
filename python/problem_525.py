"""Problem 525: Centre-curve lengths C(1,4) + C(3,4) for a rolling ellipse.
https://projecteuler.net/problem=525
Approach: When the ellipse has turned through angle phi, its centre is at height h(phi) = sqrt(a^2 sin^2 phi + b^2 cos^2 phi) above the axis, and rolling without slipping gives dx/dphi = h(phi).  Hence the centre curve has length integral_0^(2pi) sqrt(h^2 + h'^2) dphi, evaluated by the trapezoidal rule, which converges spectrally for this smooth periodic integrand.
"""
import numpy as np


def C(a, b, points=100000):
    phi = np.linspace(0, 2 * np.pi, points, endpoint=False)
    sin_phi = np.sin(phi)
    cos_phi = np.cos(phi)
    h = np.sqrt(a * a * sin_phi ** 2 + b * b * cos_phi ** 2)
    h_prime = (a * a - b * b) * sin_phi * cos_phi / h
    return float(np.sum(np.sqrt(h * h + h_prime ** 2)) * 2 * np.pi / points)


def solve():
    return f"{C(1, 4) + C(3, 4):.8f}"


if __name__ == "__main__":
    print(solve())
