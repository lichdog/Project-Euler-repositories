"""Evaluate a slowly converging divisor-sum series near q = 1.

https://projecteuler.net/problem=722

Write q = e^(-t).  The Mellin transform of sum_n sigma_k(n) e^(-nt)
is Gamma(s) zeta(s) zeta(s-k) t^(-s); shifting the contour picks up
the poles at s = k+1, s = 1 and s = 0, while the remaining integral
is exponentially small in 1/t (it is the dual Eisenstein series).
For odd k every further pole term vanishes because one of zeta(-n),
zeta(-n-k) is a trivial zero.  Hence, up to a term below
exp(-c/t) with t ~ 2^-25,
    E_k(q) = Gamma(k+1) zeta(k+1) / t^(k+1) + zeta(1-k)/t
             + zeta(0) zeta(-k).
For k = 15, the Bernoulli form of zeta(16) gives
Gamma(16) zeta(16) = 3617 * 1024 pi^16 / 255, zeta(-14) = 0,
and zeta(0) zeta(-15) = -3617/16320.  Everything is evaluated with
80-digit Decimal arithmetic; pi comes from Machin's formula.

Answer: 3.376792776502e132
"""

from decimal import Decimal, getcontext

getcontext().prec = 80


def pi_decimal():
    def arctan_inverse(x):
        # arctan(1/x) by its Taylor series.
        x = Decimal(x)
        term = 1 / x
        total = term
        x2 = x * x
        n = 1
        sign = -1
        while True:
            term /= x2
            add = term / (2 * n + 1)
            total += sign * add
            if abs(add) < Decimal(10) ** (-75):
                break
            sign = -sign
            n += 1
        return total

    return 16 * arctan_inverse(5) - 4 * arctan_inverse(239)


def format_scientific(value, digits_after=12):
    exponent = value.adjusted()  # floor(log10(value)) for value > 0
    mantissa = value.scaleb(-exponent)
    # Round to digits_after decimal places.
    quantum = Decimal(1).scaleb(-digits_after)
    mantissa = mantissa.quantize(quantum)
    if mantissa >= 10:
        mantissa = mantissa.scaleb(-1).quantize(quantum)
        exponent += 1
    return f"{mantissa:.{digits_after}f}e{exponent}"


def E_value(k, power_of_two):
    """E_k(1 - 2^-power_of_two) via the pole expansion, as a Decimal.

    Only the cases needed here (k = 1, 3, 7, 15) are implemented,
    using Gamma(k+1) zeta(k+1) = c_k pi^(k+1) with rational c_k and
    the constant term zeta(0) zeta(-k).
    """
    pi = pi_decimal()
    q = 1 - Decimal(2) ** (-power_of_two)
    t = -q.ln()
    if k == 1:
        main = pi**2 / 6 / t**2
        return main - 1 / (2 * t) + Decimal(1) / 24
    if k == 3:
        main = pi**4 / 15 / t**4
        return main - Decimal(1) / 240
    if k == 7:
        main = Decimal(8) / 15 * pi**8 / t**8
        return main - Decimal(1) / 480
    if k == 15:
        main = Decimal(3617 * 1024) / 255 * pi**16 / t**16
        return main - Decimal(3617) / 16320
    raise ValueError(k)


def solve():
    assert format_scientific(E_value(1, 4)) == "3.872155809243e2"
    assert format_scientific(E_value(3, 8)) == "2.767385314772e10"
    assert format_scientific(E_value(7, 15)) == "6.725803486744e39"
    return format_scientific(E_value(15, 25))


if __name__ == "__main__":
    print(solve())
