"""Problem 262: Find the shortest path around a mountain range at the lowest feasible elevation.
Approach: The bottleneck elevation is the maximum height on the west boundary.
At that elevation the shortest route is two tangent segments joined by the
outer contour arc; tangent angles are found by bisection and the arc length
by Simpson integration in polar coordinates about an interior centre.
Answer: 2531.205
"""
import math

import numpy as np

CENTRE = np.array([700.0, 1050.0])
START = np.array([200.0, 200.0])
FINISH = np.array([1400.0, 1400.0])


def height(x, y):
    p = 5000 - (x * x + y * y + x * y) / 200 + 12.5 * (x + y)
    q = (x * x + y * y) / 1e6 - 0.0015 * (x + y) + 0.7
    return p * np.exp(-np.abs(q))


def gradient(x, y):
    p = 5000 - (x * x + y * y + x * y) / 200 + 12.5 * (x + y)
    q = (x * x + y * y) / 1e6 - 0.0015 * (x + y) + 0.7
    px = -(2 * x + y) / 200 + 12.5
    py = -(2 * y + x) / 200 + 12.5
    qx = 2 * x / 1e6 - 0.0015
    qy = 2 * y / 1e6 - 0.0015
    h = height(x, y)
    sign = np.sign(q)
    return h * (px / p - sign * qx), h * (py / p - sign * qy)


def bottleneck():
    ys = np.linspace(0, 1600, 16001)
    i = int(np.argmax(height(0, ys)))
    lo, hi = ys[i - 1], ys[i + 1]
    for _ in range(200):
        m1 = lo + (hi - lo) * 0.3819660112501051
        m2 = hi - (hi - lo) * 0.3819660112501051
        if height(0, m1) < height(0, m2):
            lo = m1
        else:
            hi = m2
    return float(height(0, (lo + hi) / 2))


F_MIN = bottleneck()


def contour_radius(theta):
    theta = np.atleast_1d(np.array(theta, dtype=float))
    dx, dy = np.cos(theta), np.sin(theta)
    r_max = np.full(len(theta), 1e100)
    for centre, direction in ((CENTRE[0], dx), (CENTRE[1], dy)):
        positive = direction > 1e-12
        negative = direction < -1e-12
        r_max = np.where(positive,
                         np.minimum(r_max, (1600 - centre)
                                    / np.where(positive, direction, 1)),
                         r_max)
        r_max = np.where(negative,
                         np.minimum(r_max, (0 - centre)
                                    / np.where(negative, direction, -1)),
                         r_max)
    r_grid = np.linspace(0, 1600, 321)
    step = r_grid[1] - r_grid[0]
    x = CENTRE[0] + dx[:, None] * r_grid[None, :]
    y = CENTRE[1] + dy[:, None] * r_grid[None, :]
    values = np.where(r_grid[None, :] <= r_max[:, None], height(x, y), -np.inf)
    above = values >= F_MIN
    index = len(r_grid) - 1 - np.argmax(above[:, ::-1], axis=1)
    lo = r_grid[index]
    hi = np.minimum(lo + step, r_max)
    for _ in range(60):
        mid = (lo + hi) / 2
        go = height(CENTRE[0] + dx * mid, CENTRE[1] + dy * mid) >= F_MIN
        lo = np.where(go, mid, lo)
        hi = np.where(go, hi, mid)
    return lo


def contour_point(theta):
    radius = float(contour_radius([theta])[0])
    return CENTRE + radius * np.array([math.cos(theta), math.sin(theta)])


def tangent_angle(point, lo, hi):
    def value(theta):
        t = contour_point(theta)
        gx, gy = gradient(t[0], t[1])
        return (t[0] - point[0]) * gx + (t[1] - point[1]) * gy

    lo_value = value(lo)
    for _ in range(80):
        mid = (lo + hi) / 2
        if lo_value * value(mid) <= 0:
            hi = mid
        else:
            lo = mid
            lo_value = value(lo)
    return (lo + hi) / 2


def solve():
    theta_a = tangent_angle(START, math.radians(180), math.radians(240))
    theta_b = tangent_angle(FINISH, math.radians(40), math.radians(100))
    point_a = contour_point(theta_a)
    point_b = contour_point(theta_b)
    intervals = 2000
    theta = np.linspace(theta_b, theta_a, intervals + 1)
    radius = contour_radius(theta)
    dx, dy = np.cos(theta), np.sin(theta)
    gx, gy = gradient(CENTRE[0] + radius * dx, CENTRE[1] + radius * dy)
    radius_prime = -radius * (-gx * dy + gy * dx) / (gx * dx + gy * dy)
    integrand = np.sqrt(radius ** 2 + radius_prime ** 2)
    arc = (theta[1] - theta[0]) / 3 * (
        integrand[0] + integrand[-1]
        + 4 * integrand[1:-1:2].sum() + 2 * integrand[2:-1:2].sum())
    total = (np.linalg.norm(point_a - START)
             + np.linalg.norm(point_b - FINISH) + arc)
    return f"{total:.3f}"


if __name__ == "__main__":
    print(solve())
