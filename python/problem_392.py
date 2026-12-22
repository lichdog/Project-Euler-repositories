"""Problem 392: Minimum red-cell area for a 400-line rectilinear grid enmeshing the unit circle.
https://projecteuler.net/problem=392
Approach: By symmetry the optimal grid is symmetric in both axes and in
x/y.  In one quadrant, with positive gridlines a_1<...<a_200, optimality
forces a_i^2 + a_{201-i}^2 = 1 (gridline crossings on the circle) and the
red area becomes a sum over quadrant columns.  Writing a_i = sin(theta_i)
for i <= 100, the stationarity conditions give a recurrence determining
theta_2..theta_100 from theta_1, leaving one equation for theta_1, which
is solved by bisection at high precision.
"""


def _area(n):
    from mpmath import mp, mpf, sin, cos, tan, asin, sqrt, pi

    mp.dps = 50
    k = n // 2  # positive gridlines per quadrant side

    def thetas(t):
        th = [mpf(0), t]
        while len(th) - 1 < (k + 1) // 2:
            m = len(th) - 1
            s = sin(th[m]) + (cos(th[m - 1]) - cos(th[m])) / tan(th[m])
            th.append(asin(s))
        return th

    def residual(t):
        th = thetas(t)
        if k % 2 == 1:
            return th[-1] - pi / 4
        m = k // 2
        return (cos(th[m - 1]) - cos(th[m])) - (cos(th[m]) - sin(th[m])) * tan(th[m])

    # Bracket the root by scanning, then bisect.
    lo = None
    prev_t = mpf("0.001")
    prev_r = residual(prev_t)
    root = None
    for i in range(2, 400):
        t = (pi / 4) * i / 400
        r = residual(t)
        if prev_r == 0:
            root = prev_t
            break
        if r == 0 or (r < 0) != (prev_r < 0):
            lo, hi = prev_t, t
            flo = prev_r
            for _ in range(200):
                mid = (lo + hi) / 2
                fm = residual(mid)
                if (fm < 0) == (flo < 0):
                    lo, flo = mid, fm
                else:
                    hi = mid
            root = (lo + hi) / 2
            break
        prev_t, prev_r = t, r
    if root is None:
        raise RuntimeError("root not bracketed")
    th = thetas(root)
    a = [mpf(0)] * (k + 2)
    a[k + 1] = mpf(1)
    for i in range(1, k + 1):
        if i <= k // 2:
            a[i] = sin(th[i])
        elif k % 2 == 1 and i == (k + 1) // 2:
            a[i] = sqrt(mpf(1) / 2)
        else:
            a[i] = sqrt(1 - a[k + 1 - i] ** 2)
    quadrant = sum((a[i + 1] - a[i]) * a[k - i + 1] for i in range(k + 1))
    return 4 * quadrant


def solve():
    return f"{float(_area(400)):.10f}"


if __name__ == "__main__":
    print(solve())
