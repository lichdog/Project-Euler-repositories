"""Problem 970: First eight non-six digits after the decimal point of the expected kangaroo hops H(10^6).
Approach: H(x) - 2x - 2/3 is a sum of exponentials e^(lambda x)/lambda over the nonzero roots of lambda = 1 - e^(-lambda). The dominant conjugate pair (real part about -2.089) overwhelms the rest at x = 10^6, so the deviation from 2x + 2/3 is 2*Re(e^(lambda x)/lambda), computed to high precision with Decimal arithmetic; the required digits are then read off the decimal expansion of 2/3 plus this tiny deviation.
Answer: 44754029
Link: https://projecteuler.net/problem=970
"""
from decimal import Decimal, getcontext


_PI = Decimal(
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647"
)


def _sin(x):
    x = x % (2 * _PI)
    if x > _PI:
        x -= 2 * _PI
    term = x
    total = x
    k = 1
    while abs(term) > Decimal(10) ** -85:
        term = -term * x * x / ((2 * k) * (2 * k + 1))
        total += term
        k += 1
    return total


def _cos(x):
    x = x % (2 * _PI)
    if x > _PI:
        x -= 2 * _PI
    term = Decimal(1)
    total = Decimal(1)
    k = 1
    while abs(term) > Decimal(10) ** -85:
        term = -term * x * x / ((2 * k - 1) * (2 * k))
        total += term
        k += 1
    return total


def _atan(x):
    if x < 0:
        return -_atan(-x)
    if x > 1:
        return _PI / 2 - _atan(1 / x)
    # Halve the angle several times, then use the Taylor series.
    halvings = 0
    while x > Decimal("0.01"):
        x = x / (1 + (1 + x * x).sqrt())
        halvings += 1
    term = x
    total = x
    k = 1
    while abs(term) > Decimal(10) ** -85:
        term = -term * x * x * (2 * k - 1) / (2 * k + 1)
        total += term
        k += 1
    return total * (2**halvings)


def _dominant_root():
    """Root lambda = a + bi of lambda = 1 - e^(-lambda) with largest real
    part among nonzero roots; b lies in (2*pi, 2*pi + pi/2).

    The equations are a = log(sin b / b) and a = 1 - b*cot b.
    """
    getcontext().prec = 80
    pi = Decimal(
        "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647"
    )
    b = Decimal("7.4614892856542545569")
    for _ in range(30):
        # Newton step on f(b) = log(sin b / b) - 1 + b*cot b.
        sin_b = _sin(b)
        cos_b = _cos(b)
        f = (sin_b / b).ln() - 1 + b * cos_b / sin_b
        # f'(b) = cot b - 1/b + cot b - b/sin^2 b
        fp = 2 * cos_b / sin_b - 1 / b - b / (sin_b * sin_b)
        step = f / fp
        b -= step
        if abs(step) < Decimal(10) ** -70:
            break
    a = (_sin(b) / b).ln()
    return a, b, pi


def _deviation(n):
    """Return (sign, delta, t) with H(n) - 2n - 2/3 = sign * delta * 10^-t,
    where 0.1 <= delta < 1, using the dominant root pair."""
    a, b, pi = _dominant_root()
    # Phase of e^(lambda n)/lambda: theta = n*b - arg(lambda).
    arg_lambda = _atan(b / a)
    if a < 0:
        arg_lambda += pi
    theta = n * b - arg_lambda
    # Reduce theta modulo 2*pi.
    two_pi = 2 * pi
    theta = theta % two_pi
    cos_theta = _cos(theta)
    sign = 1 if cos_theta >= 0 else -1
    # log10 |deviation| = n*a/ln(10) + log10(2/|lambda|) + log10|cos theta|
    ln10 = Decimal(10).ln()
    log10_dev = (
        n * a / ln10
        + (Decimal(2) / (a * a + b * b).sqrt()).ln() / ln10
        + abs(cos_theta).ln() / ln10
    )
    # t = ceil(-log10_dev); delta = 10^(log10_dev + t) / 10, in [0.1, 1).
    t = int((-log10_dev).to_integral_value(rounding="ROUND_CEILING"))
    delta = (Decimal(10) ** (log10_dev + t)) / 10
    return sign, delta, t


def solve():
    n = 10**6
    sign, delta, _t = _deviation(n)
    # Digits of 2/3 + sign*delta*10^-t: well before position t they are all
    # sixes. The block of digits starting five places before t is the
    # decimal expansion of 2/3 + sign*delta*10^-5 (the fractional part of
    # 10^(t-5) * (2/3 + deviation)), which determines every non-six digit.
    getcontext().prec = 80
    block = Decimal(2) / 3 + sign * delta * Decimal(10) ** -5
    digits = []
    x = block
    for _ in range(60):
        x *= 10
        digit = int(x)
        digits.append(digit)
        x -= digit
    result = [d for d in digits if d != 6][:8]
    return "".join(str(d) for d in result)


if __name__ == "__main__":
    print(solve())
