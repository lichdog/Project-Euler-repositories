"""Problem 499: Probability that a gambler playing a St. Petersburg lottery with entry fee 15 never runs out of money, starting with 10^9.
https://projecteuler.net/problem=499
Approach: For the positive root theta of E[exp(-theta*(2^T-15))]=1, exp(-theta*fortune) is a martingale; optional stopping shows the ruin probability differs from exp(-theta*10^9) by less than 4e-9, so high-precision bisection for theta determines the rounded answer.
"""
from decimal import Decimal, getcontext

getcontext().prec = 50


def theta(m):
    def f(th):
        total = Decimal(0)
        power2 = Decimal(1)
        prob = Decimal(1) / 2
        for _ in range(100):
            total += prob * (-th * (power2 - m)).exp()
            power2 *= 2
            prob /= 2
        return total - 1

    lo = Decimal("1e-15")
    hi = Decimal(2)
    for _ in range(120):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def p_approx(m, s):
    return 1 - (-theta(m) * s).exp()


def solve():
    return f"{p_approx(15, 10**9):.7f}"


if __name__ == "__main__":
    print(solve())
