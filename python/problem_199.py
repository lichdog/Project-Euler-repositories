"""Problem 199: Find the fraction of area left uncovered after ten iterations of packing circles into the gaps between three unit circles in a larger circle, to eight decimal places.
Approach: Descartes' circle theorem gives the curvature of the circle inscribed in each curvilinear triangular gap; recurse over the three subgaps for ten iterations, accumulating areas.
Answer: 0.00396087
"""
import math

def solve():
    outer_radius = 1 + 2 / math.sqrt(3)
    outer_curvature = -1 / outer_radius
    covered = 3 * math.pi
    def fill(k1, k2, k3, depth):
        nonlocal covered
        k4 = k1 + k2 + k3 + 2 * math.sqrt(k1 * k2 + k2 * k3 + k3 * k1)
        covered += math.pi / (k4 * k4)
        if depth == 10:
            return
        fill(k1, k2, k4, depth + 1)
        fill(k2, k3, k4, depth + 1)
        fill(k3, k1, k4, depth + 1)
    fill(1.0, 1.0, 1.0, 1)
    for _ in range(3):
        fill(1.0, 1.0, outer_curvature, 1)
    uncovered = 1 - covered / (math.pi * outer_radius ** 2)
    return f"{uncovered:.8f}"
if __name__ == "__main__":
    print(solve())
