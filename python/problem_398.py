"""Problem 398: Expected second-shortest segment when cutting a rope of length 10^7 into 100 pieces at integer points.
https://projecteuler.net/problem=398
Approach: Sum the tail probabilities P(second shortest >= t).  At most one
segment may be shorter than t; counting compositions and simplifying with
the hockey-stick identity gives a difference of two binomial ratios, which
are evaluated for all t with NumPy products.
"""
import numpy as np


def _expected(n, m):
    # t = 1 .. t_max where the first binomial term can be nonzero.
    t_max = (n - m) // (m - 1) + 1
    t = np.arange(1, t_max + 1, dtype=np.float64)
    # A_t = C(n-(m-1)(t-1)-1, m-1) / C(n-1, m-1)
    # B_t = C(n-m(t-1)-1,     m-1) / C(n-1, m-1)
    a = np.ones_like(t)
    b = np.ones_like(t)
    for i in range(m - 1):
        a *= (n - (m - 1) * (t - 1) - 1 - i) / (n - 1 - i)
        b *= (n - m * (t - 1) - 1 - i) / (n - 1 - i)
    # Binomial coefficients with top < m-1 are zero; the product formula
    # can produce spurious nonzero values there, so mask them out.
    a[n - (m - 1) * (t - 1) - 1 < m - 1] = 0.0
    b[n - m * (t - 1) - 1 < m - 1] = 0.0
    probs = m * a - (m - 1) * b
    return float(probs.sum())


def solve():
    return f"{_expected(10 ** 7, 100):.5f}"


if __name__ == "__main__":
    print(solve())
