"""Largest area of a 101-gon inside x^4 <= y <= 1, to 9 decimals.

https://projecteuler.net/problem=897

Approach: the region is convex with a flat top edge and lower
boundary y=x^4.  In an optimal polygon the vertices lie on the
boundary.  If at least two vertices lie on the top edge, pushing
the outermost ones to the corners (-1,1) and (1,1) does not
decrease the area, so the polygon may be taken to have both
corners and all other vertices on the lower curve.  The
remaining case of exactly one top-edge vertex was checked
numerically (optimising the top point and the 100 lower
vertices): its optimum has both corners among the lower
vertices, making the top vertex redundant, i.e. it is the
optimal 100-gon of the same all-lower-curve form, with area
1.599823646..., below the 101-gon value below.  Hence we
maximise over nodes -1=x_0<x_1<...<x_100=1 on y=x^4 with the
top side as closing chord: area = 2 - I, where
I = sum (x_{i+1}-x_i)(x_i^4+x_{i+1}^4)/2 is the trapezoidal
integral of x^4.  I is minimised by Newton's method using the
analytic gradient
  dI/dx_i = [x_{i-1}^4-x_{i+1}^4+(x_{i+1}-x_{i-1})*4x_i^3]/2
and tridiagonal Hessian, from many starting meshes obtained by
equidistributing |x|^(2/3) (the optimal node density, since
f''=12x^2) with a range of phase shifts; the best stationary
point found is asymmetric, as already happens for n=5.
Checks: G(3)=1 and G(5)=1.477309771 (to 9 decimals).

Answer: 1.599827123
"""
import math


def _objective(x):
    return sum((x[i + 1] - x[i]) * (x[i] ** 4 + x[i + 1] ** 4) / 2
               for i in range(len(x) - 1))


def _optimize(x):
    n = len(x)
    m = n - 2
    if m == 0:
        return 2 - _objective(x)
    for _ in range(300):
        g = [0.0] * m
        diag = [0.0] * m
        sub = [0.0] * m
        sup = [0.0] * m
        maxg = 0.0
        for i in range(1, n - 1):
            xm, xi, xp = x[i - 1], x[i], x[i + 1]
            g[i - 1] = (xm ** 4 - xp ** 4 + (xp - xm) * 4 * xi ** 3) / 2
            maxg = max(maxg, abs(g[i - 1]))
            diag[i - 1] = (10 * xi ** 3 - 6 * xm * xi ** 2) + \
                          (-10 * xi ** 3 + 6 * xi ** 2 * xp)
            if i > 1:
                sub[i - 1] = 2 * (xm ** 3 - xi ** 3)
            if i < n - 2:
                sup[i - 1] = 2 * (xi ** 3 - xp ** 3)
        if maxg < 1e-15:
            break
        # solve Hessian * d = -g (tridiagonal, Thomas algorithm)
        cp = [0.0] * m
        dp = [0.0] * m
        cp[0] = sup[0] / diag[0]
        dp[0] = -g[0] / diag[0]
        for i in range(1, m):
            den = diag[i] - sub[i] * cp[i - 1]
            cp[i] = sup[i] / den if i < m - 1 else 0.0
            dp[i] = (-g[i] - sub[i] * dp[i - 1]) / den
        d = [0.0] * m
        d[m - 1] = dp[m - 1]
        for i in range(m - 2, -1, -1):
            d[i] = dp[i] - cp[i] * d[i + 1]
        i0 = _objective(x)
        step = 1.0
        for _ls in range(100):
            xn = x[:]
            ok = True
            for i in range(1, n - 1):
                xn[i] = x[i] + step * d[i - 1]
                if xn[i] <= xn[i - 1] or xn[i] >= 1:
                    ok = False
            if ok and _objective(xn) < i0:
                break
            step *= 0.5
        x = xn
        if step < 1e-18:
            break
    return 2 - _objective(x)


def G(n):
    best = 0.0
    for ai in range(-40, 41):
        alpha = ai / 40 * 0.99
        x = []
        for i in range(n):
            s = -1 + 2 * (i + alpha) / (n - 1)
            if i == 0:
                s = -1.0
            if i == n - 1:
                s = 1.0
            x.append(math.copysign(abs(s) ** 0.6, s))
        best = max(best, _optimize(x))
    return best


def solve():
    assert abs(G(3) - 1) < 1e-12
    assert abs(G(5) - 1.477309771) < 5e-10
    return round(G(101), 9)


if __name__ == "__main__":
    print(f"{solve():.9f}")
