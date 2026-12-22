"""Problem 471: Sum of incircle radii over all admissible ellipse parameters up to 10^11, in scientific notation to ten significant digits.
https://projecteuler.net/problem=471
Approach: The incircle radius simplifies to r(a,b) = b(a-2b)/(a-b).  Substituting d=a-b turns each term into 3a-2d-a^2/d; summing over a first leaves a polynomial in n and d plus a multiple of a harmonic-number difference, which is evaluated to high precision with the Euler-Maclaurin expansion.
Answer: {ans}
"""
from decimal import Decimal, getcontext
from fractions import Fraction

def _sum_d(l, r):
    if r < l:
        return 0
    return (l + r) * (r - l + 1) // 2

def _sum_d2(l, r):
    if r < l:
        return 0
    def s(m):
        return m * (m + 1) * (2 * m + 1) // 6
    return s(r) - s(l - 1)

def _harmonic_difference(n, m):
    """H_{n-1} - H_m for large n, m, as a Decimal."""
    getcontext().prec = 50
    def tail(x):
        x = Decimal(x)
        return (1 / (2 * x) - 1 / (12 * x * x) + 1 / (120 * x ** 4)
                - 1 / (252 * x ** 6) + 1 / (240 * x ** 8)
                - 1 / (132 * x ** 10))
    return (Decimal(n - 1) / Decimal(m)).ln() + tail(n - 1) - tail(m)

def _g(n):
    m = n // 2
    # d = 2..m contributes (d^2-1)/6.
    poly = Fraction(_sum_d2(2, m) - max(0, m - 1), 6)
    # d = m+1..n-1 contributes 3n^2/2+3n/2+1/6-(2n+1)d+5d^2/6,
    # minus S2(n)/d where S2(n)=n(n+1)(2n+1)/6.
    l, r = m + 1, n - 1
    if r >= l:
        count = r - l + 1
        poly += (Fraction(3 * n * n + 3 * n, 2) + Fraction(1, 6)) * count
        poly -= (2 * n + 1) * _sum_d(l, r)
        poly += Fraction(5, 6) * _sum_d2(l, r)
    s2n = Fraction(n * (n + 1) * (2 * n + 1), 6)
    getcontext().prec = 50
    value = Decimal(poly.numerator) / Decimal(poly.denominator)
    value -= (Decimal(s2n.numerator) / Decimal(s2n.denominator)
              * _harmonic_difference(n, m))
    return value

def solve(n=10 ** 11):
    value = _g(n)
    exponent = value.adjusted()
    mantissa = value.scaleb(-exponent)
    return f"{mantissa:.9f}e{exponent}"

if __name__ == "__main__":
    print(solve())
