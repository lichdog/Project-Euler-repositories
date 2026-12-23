"""Expected package distance for randomly instructed drones.

https://projecteuler.net/problem=724

Each second one drone is chosen uniformly and its speed increases by
1.  If X is the second at which the last drone receives its first
instruction (a coupon-collector time), packages are dropped one
second later.  An instruction issued s seconds before the drop adds
s centimetres to the total distance summed over all drones, and the
instructions are issued 1, 2, ..., X seconds before the drop, so the
total distance is X(X+1)/2 and the expected distance per drone is
E[X(X+1)] / (2n).  The coupon-collector time is a sum of independent
geometrics with success probabilities k/n, giving mean n H_n and
variance n^2 H_n^(2) - n H_n; substituting,
    E(n) = n (H_n^2 + H_n^(2)) / 2.
For n = 10^8 the harmonic numbers are evaluated by Euler-Maclaurin
expansions in 50-digit Decimal arithmetic, far more precision than
rounding to the nearest integer requires.

Answer: 18128250110
"""

from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 50

# Euler-Mascheroni constant to 50 significant digits.
GAMMA = Decimal("0.57721566490153286060651209008240243104215933593992")


def pi_decimal():
    def arctan_inverse(x):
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
            if abs(add) < Decimal(10) ** (-48):
                break
            sign = -sign
            n += 1
        return total

    return 16 * arctan_inverse(5) - 4 * arctan_inverse(239)


def E_exact(n):
    h = sum(Fraction(1, k) for k in range(1, n + 1))
    h2 = sum(Fraction(1, k * k) for k in range(1, n + 1))
    return n * (h * h + h2) / 2


def E_large(n):
    n_dec = Decimal(n)
    # H_n = ln n + gamma + 1/(2n) - 1/(12n^2) + 1/(120n^4) - ...
    h = (
        n_dec.ln()
        + GAMMA
        + 1 / (2 * n_dec)
        - 1 / (12 * n_dec**2)
        + 1 / (120 * n_dec**4)
    )
    # H_n^(2) = pi^2/6 - 1/n + 1/(2n^2) - 1/(6n^3) + 1/(30n^5) - ...
    pi = pi_decimal()
    h2 = (
        pi * pi / 6
        - 1 / n_dec
        + 1 / (2 * n_dec**2)
        - 1 / (6 * n_dec**3)
        + 1 / (30 * n_dec**5)
    )
    return n_dec * (h * h + h2) / 2


def solve():
    assert E_exact(2) == Fraction(7, 2)
    assert E_exact(5) == Fraction(12019, 720)
    assert abs(float(E_exact(100)) - 1427.193470) < 1e-6
    value = E_large(10**8)
    return int(value.to_integral_value(rounding="ROUND_HALF_UP"))


if __name__ == "__main__":
    print(solve())
