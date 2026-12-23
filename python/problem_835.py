"""Perimeters of Pythagorean triangles with two consecutive sides.

https://projecteuler.net/problem=835

Two families.  Leg and hypotenuse consecutive: sides
(a, (a^2-1)/2, (a^2+1)/2) for odd a >= 3, perimeter a(a+1); for
N = 10^(10^10) = t^2 this is a closed-form sum over odd a <= t-1, evaluated
modulo 1234567891 with t handled through its exponent.  Consecutive legs:
a^2 + (a+1)^2 = c^2 gives perimeters 12, 70, 408, ... with
(2a+1) + c*sqrt(2) = (1+sqrt(2))^e for odd e >= 3 and perimeter the sum of
the two coefficients; the number of terms is found from a high-precision
logarithm and their sum is a geometric series in Z[sqrt(2)] modulo the
modulus.  The 3-4-5 triangle lies in both families and is counted once.

Answer: 1050923942
"""
import math
from decimal import Decimal, getcontext

MOD = 1234567891


def family2_perimeters(limit):
    out, prev, cur = [], None, 12
    while cur <= limit:
        out.append(cur)
        prev, cur = cur, 6 * cur - prev if prev is not None else 70
    return out


def s_finite(n):
    total = sum(a * (a + 1) for a in range(3, int(math.isqrt(n)) + 2, 2)
                if a * (a + 1) <= n)
    total += sum(family2_perimeters(n))
    if n >= 12:
        total -= 12
    return total


def pair_mul(x, y):
    return ((x[0] * y[0] + 2 * x[1] * y[1]) % MOD,
            (x[0] * y[1] + x[1] * y[0]) % MOD)


def geom_sum(ratio, terms):
    """Sum_{i=0}^{terms-1} ratio^i in Z[sqrt(2)] modulo MOD."""
    if terms == 1:
        return (1, 0)
    half = geom_sum(ratio, terms // 2)
    power = (1, 0)
    base, e = ratio, terms // 2
    while e:
        if e & 1:
            power = pair_mul(power, base)
        base = pair_mul(base, base)
        e >>= 1
    total = (half[0] + pair_mul(power, half)[0],
             half[1] + pair_mul(power, half)[1])
    if terms % 2:
        last = pair_mul(power, power)
        total = (total[0] + last[0], total[1] + last[1])
    return (total[0] % MOD, total[1] % MOD)


def solve():
    assert s_finite(100) == 258
    assert s_finite(10000) == 172004
    # Family 1: q = t/2 with t = 10^(5*10^9).
    q_mod = 5 * pow(10, 5 * 10 ** 9 - 1, MOD) % MOD
    sum1 = q_mod * (q_mod + 1) % MOD * (4 * q_mod - 1) % MOD
    sum1 = sum1 * pow(3, -1, MOD) % MOD
    sum1 = (sum1 - 2) % MOD
    # Family 2: largest odd e with alpha*(1+sqrt2)^e <= 10^(10^10),
    # alpha = (1 + 1/sqrt2)/2; the conjugate term is below 0.15 in size and
    # the logarithmic bound is nowhere near an integer.
    getcontext().prec = 60
    ln10 = Decimal(10).ln()
    ln_r = (Decimal(1) + Decimal(2).sqrt()).ln()
    alpha = (1 + 1 / Decimal(2).sqrt()) / 2
    bound = (Decimal(10) ** 10 * ln10 - alpha.ln()) / ln_r
    e_max = int(bound)
    if e_max % 2 == 0:
        e_max -= 1
    terms = (e_max - 3) // 2 + 1
    # Sum (1+sqrt2)^(3+2j) = (1+sqrt2)^3 * sum (3+2sqrt2)^j.
    r_cubed = (7, 5)
    series = geom_sum((3, 2), terms)
    total_pair = pair_mul(r_cubed, series)
    sum2 = (total_pair[0] + total_pair[1]) % MOD
    ans = (sum1 + sum2 - 12) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
