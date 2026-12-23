"""
Project Euler 770: Delphi Flip
https://projecteuler.net/problem=770

Smallest n for which the first player can guarantee ending with at
least 1.9999 grams when the opponent must take n times and give n
times.

Approach: let v(t, g) be the guaranteed final multiplier with t takes
and g gives remaining.  Balancing the two outcomes of the optimal
bet gives v(t, g) = 2 / (1/v(t-1, g) + 1/v(t, g-1)), so the
reciprocals u = 1/v satisfy the averaging recurrence
u(t, g) = (u(t-1, g) + u(t, g-1)) / 2 with u(0, g) = 2^-g and
u(t, 0) = 1.  Solving this recurrence on the diagonal gives
u(n, n) = 1/2 + C(2n-1, n) / 4^n, which reproduces g(1.7) = 10.
The required n is the first with C(2n-1, n)/4^n <= 1/1.9999 - 1/2;
it is located by binary search using 50-digit log-gamma evaluation,
which easily separates consecutive values at this size.

Answer: 127311223
"""

from mpmath import exp, log, loggamma, mp, mpf

mp.dps = 50


def diagonal_term(n: int):
    """C(2n-1, n) / 4^n at high precision."""
    return exp(loggamma(2 * n) - loggamma(n + 1) - loggamma(n) - n * log(4))


def solve() -> int:
    target = mpf(1) / mpf("1.9999") - mpf(1) / 2
    lo, hi = 1, 200_000_000
    while lo < hi:
        mid = (lo + hi) // 2
        if diagonal_term(mid) <= target:
            hi = mid
        else:
            lo = mid + 1
    print(lo)
    return lo


if __name__ == "__main__":
    solve()
