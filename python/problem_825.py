"""Project Euler 825: chasing game on a circular track, summed to 10^14.
https://projecteuler.net/problem=825

Approach: eliminating the distance states of the game shows
S(n) = a_n / b_n where a_n = 3a_{n-1} + 3a_{n-2} - a_{n-3} and
b_n = 8b_{n-1} - 18b_{n-2} + 8b_{n-3} - b_{n-4}.  Solving these gives
S(n) = 1/(n - c) + O((2 - sqrt(3))^n) with c = (3 + sqrt(3))/6, so the
sum to 10^14 splits into a digamma closed form for the shifted harmonic
part plus a correction sum that has converged to far below 10^-40 by
n = 80.  Everything is evaluated at 50-digit precision with mpmath.

Answer: 32.34481054
"""
from mpmath import digamma, mp, mpf, sqrt

mp.dps = 50


def solve(n=10**14):
    a = [0] * 100
    b = [0] * 100
    a[2], a[3], a[4] = 7, 35, 121
    b[2], b[3], b[4], b[5] = 11, 73, 395, 1933
    for i in range(5, 100):
        a[i] = 3 * a[i - 1] + 3 * a[i - 2] - a[i - 3]
    for i in range(6, 100):
        b[i] = 8 * b[i - 1] - 18 * b[i - 2] + 8 * b[i - 3] - b[i - 4]
    c = (3 + sqrt(3)) / 6
    corr = sum(mpf(a[i]) / b[i] - 1 / (i - c) for i in range(2, 81))
    total = digamma(n + 1 - c) - digamma(2 - c) + corr
    out = f"{float(total):.8f}"
    print(out)
    return out


if __name__ == "__main__":
    solve()
