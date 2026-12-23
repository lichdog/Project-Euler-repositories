"""Problem 645: Expected number of emperors until every day is a holiday.
https://projecteuler.net/problem=645
Approach: Give each day an independent exponential clock (rate 1/D) for its
first birthday; emperors then arrive as a rate-1 Poisson process and the
expected count equals the expected completion time.  By time t each day is
seeded independently with probability p = 1 - exp(-t/D), and the closure
rule fills the whole cycle iff no two consecutive days are unseeded.  That
probability is lambda_+^D + lambda_-^D for the eigenvalues lambda of the
two-state transfer matrix, so the expectation is D times the integral over
u = t/D of 1 - lambda_+^D - lambda_-^D.  The integrand has a sharp
transition for large D, so it is integrated in high precision with mpmath
over split intervals.
"""
from mpmath import exp, inf, mp, quad, sqrt

mp.dps = 30


def expected(d):
    def integrand(u):
        p = 1 - exp(-u)
        q = exp(-u)
        disc = sqrt(p * p + 4 * p * q)
        lam_plus = (p + disc) / 2
        lam_minus = (p - disc) / 2
        return 1 - lam_plus**d - lam_minus**d

    return d * quad(integrand, [0, 1, 2, 3, 5, inf])


def solve():
    return f"{float(expected(10000)):.4f}"


if __name__ == "__main__":
    print(solve())
