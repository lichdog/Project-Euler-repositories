"""Problem 906: Probability that three random preference orders have a Condorcet winner among n options.
Approach: By symmetry and representing preferences by independent uniform scores, integrating out one score reduces the probability to a two-dimensional integral over the unit square; it is evaluated by tensor Gauss-Legendre quadrature on geometrically refined panels near the axes, where the integrand concentrates.
Answer: 0.0195868911
Link: https://projecteuler.net/problem=906
"""
import numpy as np


def probability(n, panels=30, gl=16):
    edges = [0.0] + [2.0 ** -k for k in range(panels, -1, -1)]
    xg, wg = np.polynomial.legendre.leggauss(gl)
    nodes = []
    weights = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        nodes.append((lo + hi) / 2 + (hi - lo) / 2 * xg)
        weights.append((hi - lo) / 2 * wg)
    nodes = np.concatenate(nodes)
    weights = np.concatenate(weights)
    x = nodes[:, None]
    y = nodes[None, :]
    denom = x + y - 2 * x * y
    numer = (1 - x * y) ** n - ((1 - x) * (1 - y)) ** n
    integrand = numer / denom
    return float(weights @ integrand @ weights)


def solve():
    return f"{probability(20000):.10f}"


if __name__ == "__main__":
    print(solve())
