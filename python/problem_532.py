"""Problem 532: Total path length for the fewest chasing nanobots on a sphere whose individual paths exceed 1000.
https://projecteuler.net/problem=532
Approach: By symmetry all bots share a latitude; integrating the latitude motion gives the path length in terms of k = 1-cos(2pi/n), with the near-equator singularity extracted analytically as an artanh term and a smooth remainder done by Gauss-Legendre quadrature.
"""
from math import atanh, cos, pi, sqrt

import numpy as np

A = 0.999  # sin of the initial colatitude (small-circle radius)
_GL_X, _GL_W = np.polynomial.legendre.leggauss(200)


def path_length(n):
    k = 1 - cos(2 * pi / n)
    # L = [sqrt(2-k) artanh(A) + k * I] / sqrt(k),
    # I = int_0^A ds / (sqrt(2-k s^2) + sqrt(2-k)).
    s = 0.5 * A * (_GL_X + 1)
    integral = 0.5 * A * float(
        np.sum(_GL_W / (np.sqrt(2 - k * s * s) + sqrt(2 - k)))
    )
    return (sqrt(2 - k) * atanh(A) + k * integral) / sqrt(k)


def solve():
    lo, hi = 3, 10000
    while lo < hi:
        mid = (lo + hi) // 2
        if path_length(mid) > 1000:
            hi = mid
        else:
            lo = mid + 1
    return f"{lo * path_length(lo):.2f}"


if __name__ == "__main__":
    print(solve())
