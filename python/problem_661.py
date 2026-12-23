"""Problem 661: Expected number of times A leads in a long chess match.
https://projecteuler.net/problem=661
Approach: With killing probability p after each game, the expected count is
a resolvent sum over the score-difference random walk.  The resolvent is
geometric on each side of zero, with ratio the small root of
q p_B r^2 + (q p_draw - 1) r + q p_A = 0, which simplifies to a closed
form.  Decimal arithmetic at 60 digits keeps the large sum accurate to
well beyond the required four decimal places.
"""
from decimal import Decimal, getcontext

getcontext().prec = 60


def expected_leads(p_a, p_b, p):
    q = 1 - p
    p_draw = 1 - p_a - p_b
    # Small root of q p_B r^2 + (q p_draw - 1) r + q p_A, stably.
    disc = (q * p_draw - 1) ** 2 - 4 * q * q * p_a * p_b
    r = 2 * q * p_a / (1 - q * p_draw + disc.sqrt())
    return r * r / (q * q * (p_a - p_b * r * r) * (1 - r))


def total(n):
    result = Decimal(0)
    for k in range(3, n + 1):
        root = Decimal(k + 3).sqrt()
        p_a = 1 / root
        p_b = p_a + Decimal(1) / (k * k)
        p = Decimal(1) / (k * k * k)
        result += expected_leads(p_a, p_b, p)
    return result


def solve():
    return f"{total(50):.4f}"


if __name__ == "__main__":
    print(solve())
