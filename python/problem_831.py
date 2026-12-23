"""Leading base-7 digits of a triple binomial sum.

https://projecteuler.net/problem=831

Extracting coefficients, C(j+5+6i, j+5) = [t^(j+5)] (1-t)^(-6i-1), the inner
sum over i collapses and then the sum over j gives
    g(m) = [t^5] (1-t)^(-1) F(t)^m,
    F(t) = 1 + ((1-t)^(-6) - 1)/t = 7 + 21t + 56t^2 + ...
Hence g(m) = 7^m P(m) where P is a degree-5 polynomial, computed exactly
with fractions from the series for (F/7)^m.  Multiplying by 7^m only shifts
the base-7 expansion, so the leading digits come from P(142857) alone.

Answer: 5226432553
"""
import math
from fractions import Fraction

# Coefficients of F(t)/7 up to t^5.
F = [Fraction(1)] + [Fraction(math.comb(k + 6, 5), 7) for k in range(1, 6)]


def poly_mul(a, b, deg=5):
    out = [Fraction(0)] * (deg + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j <= deg:
                out[i + j] += x * y
    return out


def p_polynomial():
    """Coefficients (in m) of P(m) = sum_{k<=5} [t^k] (F/7)^m.

    Series coefficients are polynomials in m, stored as lists of Fractions.
    """
    # log(F/7) as a t-series with rational coefficients.
    deriv = [k * F[k] for k in range(1, 6)]
    inv_f = [Fraction(1)] + [Fraction(0)] * 5
    for k in range(1, 6):
        inv_f[k] = -sum(F[i] * inv_f[k - i] for i in range(1, k + 1))
    log_f = [Fraction(0)] * 6
    for k in range(1, 6):
        log_f[k] = sum(deriv[i - 1] * inv_f[k - i] for i in range(1, k + 1)) / k
    # exp(m * log_f): t-series whose coefficients are polynomials in m.
    exp_series = [[Fraction(1)]] + [[Fraction(0)] for _ in range(5)]
    for k in range(1, 6):
        coeff = [Fraction(0)] * (k + 1)
        for i in range(1, k + 1):
            # (m * log_f[i]) * exp_series[k-i], times i/k (exp derivative rule)
            prev = exp_series[k - i]
            for d, c in enumerate(prev):
                if d + 1 <= k:
                    coeff[d + 1] += Fraction(i, k) * log_f[i] * c
        exp_series[k] = coeff
    total = [Fraction(0)] * 6
    for coeff in exp_series:
        for d, c in enumerate(coeff):
            total[d] += c
    return total


P = p_polynomial()


def p_value(m):
    return sum(c * m ** d for d, c in enumerate(P))


def g_value(m):
    return 7 ** m * p_value(m)


def solve():
    assert g_value(10) == 127278262644918
    p = p_value(142857)
    # Find e with 7^e <= p < 7^(e+1).
    e = int(math.log(float(p), 7))
    while Fraction(7) ** e > p:
        e -= 1
    while Fraction(7) ** (e + 1) <= p:
        e += 1
    lead = int(p / Fraction(7) ** (e - 9))
    digits = []
    for _ in range(10):
        digits.append(str(lead % 7))
        lead //= 7
    ans = "".join(reversed(digits))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
