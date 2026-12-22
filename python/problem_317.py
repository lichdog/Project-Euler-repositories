"""Problem 317: Volume of the region reached by firecracker fragments. https://projecteuler.net/problem=317
Approach: The envelope of the trajectories is the paraboloid of safety z = H - g r^2/(2 v^2) with H = 100 + v^2/(2g); integrating it over the disc where it meets the ground gives pi H^2 v^2 / g.
Answer: 1856532.8455
"""
import math

def solve():
    v, g, height = 20.0, 9.81, 100.0
    h = height + v * v / (2 * g)
    volume = math.pi * h * h * v * v / g
    return f"{volume:.4f}"

if __name__ == "__main__":
    print(solve())
