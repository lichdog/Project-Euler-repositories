"""Problem 667: Largest equilateral pentagon that fits through an L corridor.
https://projecteuler.net/problem=667
Approach: The optimal pentagon is symmetric, with a reflex vertex fitting
the inner corner and the opposite side touching the outer walls at 45
degrees.  It is described by the distance t from the reflex vertex to the
opposite side (side length 1) and a scale s.  For a given orientation the
best translation pushes the pentagon against both outer walls; feasibility
is then that the inner-corner quadrant stays empty, which for the critical
orientations means the reflex edge passes through the inner corner.  The
optimum balances the straight-arm width constraint against that critical
inner-corner constraint, with the critical angle minimising the latter;
the resulting equations are solved at 50-digit precision.
"""
import math
from decimal import Decimal

import mpmath as mp


def _shape(t):
    """Vertices (unit side) and area for symmetry parameter t."""
    d = math.hypot(t, 0.5)
    h = math.sqrt(max(0.0, 1.0 - d * d / 4.0))
    ax = t / 2 - h * 0.5 / d
    ay = 0.25 + h * t / d
    pts = [(ax, ay), (t, 0.5), (t, -0.5), (ax, -ay), (0.0, 0.0)]
    area = abs(
        sum(
            pts[i][0] * pts[(i + 1) % 5][1] - pts[(i + 1) % 5][0] * pts[i][1]
            for i in range(5)
        )
    ) / 2
    return ax, ay, area


def _s_critical(t, theta):
    """Scale at which the reflex edge passes through the inner corner."""
    ax, ay, _ = _shape(t)
    c, s = math.cos(theta), math.sin(theta)
    ra_x = ax * c - ay * s
    ra_y = ax * s + ay * c
    max_y = t * s + 0.5 * c                       # vertex B against top wall
    max_x = max(t * c + 0.5 * s, ax * c + ay * s)  # vertex C or D, right wall
    denominator = max_x * ra_y - max_y * ra_x
    if denominator <= 0:
        return float("inf")
    return (ra_y - ra_x) / denominator


def _s_max(t):
    ax, _, _ = _shape(t)
    width = 1.0 / (t - ax)
    # Minimise the critical scale over orientation, coarse scan then refine.
    thetas = [math.radians(45 + 45 * i / 900) for i in range(901)]
    values = [_s_critical(t, theta) for theta in thetas]
    i = min(range(len(values)), key=lambda j: values[j])
    lo = thetas[max(0, i - 1)]
    hi = thetas[min(len(thetas) - 1, i + 1)]
    for _ in range(200):
        m1 = lo + (hi - lo) / 3
        m2 = hi - (hi - lo) / 3
        if _s_critical(t, m1) < _s_critical(t, m2):
            hi = m2
        else:
            lo = m1
    critical = _s_critical(t, (lo + hi) / 2)
    return min(width, critical), (lo + hi) / 2


def _area(t):
    _, _, area = _shape(t)
    scale, _ = _s_max(t)
    return area * scale * scale


def _refine(t0, theta0):
    """Solve width = critical scale and d(critical)/d(theta) = 0 precisely."""
    mp.mp.dps = 50

    def shape_mp(t):
        d = mp.sqrt(t * t + mp.mpf("0.25"))
        h = mp.sqrt(1 - d * d / 4)
        ax = t / 2 - h / (2 * d)
        ay = mp.mpf("0.25") + h * t / d
        pts = [(ax, ay), (t, mp.mpf("0.5")), (t, mp.mpf("-0.5")), (ax, -ay), (mp.mpf(0), mp.mpf(0))]
        area = abs(
            sum(
                pts[i][0] * pts[(i + 1) % 5][1]
                - pts[(i + 1) % 5][0] * pts[i][1]
                for i in range(5)
            )
        ) / 2
        return ax, ay, area

    def s_critical_mp(t, theta):
        ax, ay, _ = shape_mp(t)
        c, s = mp.cos(theta), mp.sin(theta)
        ra_x = ax * c - ay * s
        ra_y = ax * s + ay * c
        max_y = t * s + mp.mpf("0.5") * c
        max_x = t * c + mp.mpf("0.5") * s  # vertex C is the rightmost here
        return (ra_y - ra_x) / (max_x * ra_y - max_y * ra_x)

    def equations(t, theta):
        ax, _, _ = shape_mp(t)
        width = 1 / (t - ax)
        return (
            width - s_critical_mp(t, theta),
            mp.diff(lambda th: s_critical_mp(t, th), theta),
        )

    t_sol, theta_sol = mp.findroot(
        equations, (mp.mpf(str(t0)), mp.mpf(str(theta0))), tol=mp.mpf("1e-40")
    )
    ax, _, area = shape_mp(t_sol)
    scale = 1 / (t_sol - ax)
    return area * scale * scale


def solve():
    # Coarse scan, then ternary refinement of the (unimodal) area in t.
    grid = [0.5 + 0.01 * i for i in range(41)]
    peak = max(grid, key=_area)
    lo, hi = peak - 0.01, peak + 0.01
    for _ in range(200):
        m1 = lo + (hi - lo) / 3
        m2 = hi - (hi - lo) / 3
        if _area(m1) < _area(m2):
            lo = m1
        else:
            hi = m2
    t_opt = (lo + hi) / 2
    _, theta_opt = _s_max(t_opt)
    area = _refine(t_opt, theta_opt)
    return str(Decimal(mp.nstr(area, 30)).quantize(Decimal("1e-10")))


if __name__ == "__main__":
    print(solve())
