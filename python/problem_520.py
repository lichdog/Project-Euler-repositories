"""Problem 520: Sum of simber counts Q(2^u) for u = 1..39, modulo 1000000123.
https://projecteuler.net/problem=520
Approach: Exponential generating functions for the digit-count parities (cosh for even digits, 1+sinh for odd digits, with the leading digit distinguished) expand as a Laurent polynomial in e^x; the count of length-l simbers is then sum_k c_k k^(l-1), and summing over l gives geometric series.
"""
from fractions import Fraction

MOD = 1_000_000_123


def multiply(p, q):
    out = {}
    for a, ca in p.items():
        for b, cb in q.items():
            out[a + b] = out.get(a + b, Fraction(0)) + ca * cb
    return {k: v for k, v in out.items() if v}


def power(p, e):
    out = {0: Fraction(1)}
    for _ in range(e):
        out = multiply(out, p)
    return out


def coefficients():
    # Laurent polynomials in y = e^x.
    sinh = {1: Fraction(1, 2), -1: Fraction(-1, 2)}
    cosh = {1: Fraction(1, 2), -1: Fraction(1, 2)}
    one_plus_sinh = {0: Fraction(1), 1: Fraction(1, 2), -1: Fraction(-1, 2)}
    # Leading digit odd (5 choices): remaining digits contribute
    # cosh * (1+sinh)^4 * cosh^5.  Leading digit even and nonzero
    # (4 choices): sinh * (1+sinh)^5 * cosh^4.
    odd_lead = multiply(power(one_plus_sinh, 4), power(cosh, 6))
    even_lead = multiply(sinh, multiply(power(one_plus_sinh, 5), power(cosh, 4)))
    out = {}
    for k, v in odd_lead.items():
        out[k] = out.get(k, Fraction(0)) + 5 * v
    for k, v in even_lead.items():
        out[k] = out.get(k, Fraction(0)) + 4 * v
    return out


COEFFS = coefficients()


def Q(n):
    total = 0
    for k, c in COEFFS.items():
        c_mod = c.numerator * pow(c.denominator, -1, MOD) % MOD
        if k == 1:
            geometric = n % MOD
        else:
            geometric = (pow(k, n, MOD) - 1) * pow(k - 1, -1, MOD) % MOD
        total = (total + c_mod * geometric) % MOD
    return total


def solve():
    return sum(Q(2 ** u) for u in range(1, 40)) % MOD


if __name__ == "__main__":
    print(solve())
