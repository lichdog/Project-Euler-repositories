"""Problem 978: Skewness of X_50 for X_0=0, X_1=1,
X_t = X_{t-1} +/- |X_{t-2}| with equal probability.
Approach: E[X_t]=1. Writing a_t=E[X_t^2] and c_t=E[X_t^3], conditioning on
the past gives a_t=a_{t-1}+a_{t-2} and
c_t=c_{t-1}+3*E[X_{t-1} X_{t-2}^2]; but
E[X_{t-1} X_{t-2}^2]=E[X_{t-2}^3]=c_{t-2} (the signed jump into X_{t-1}
has conditional mean zero), so c_t=c_{t-1}+3 c_{t-2}. Both recurrences
are evaluated in exact integers and the skewness
(c_t-3 a_t+2)/(a_t-1)^(3/2) is formed in high-precision decimal.
Answer: 254.54470757
Link: https://projecteuler.net/problem=978
"""
from decimal import Decimal, getcontext


def skewness(t):
    a_prev, a_cur = 0, 1   # a_0, a_1
    c_prev, c_cur = 0, 1   # c_0, c_1
    if t == 0:
        raise ValueError("degenerate")
    for _ in range(2, t + 1):
        a_prev, a_cur = a_cur, a_cur + a_prev
        c_prev, c_cur = c_cur, c_cur + 3 * c_prev
    getcontext().prec = 60
    var = Decimal(a_cur - 1)
    return Decimal(c_cur - 3 * a_cur + 2) / (var * var.sqrt())


def solve():
    assert abs(skewness(5) - Decimal("0.75")) < Decimal("1e-50")
    assert abs(skewness(10) - Decimal("2.50997097")) < Decimal("5e-9")
    return f"{skewness(50):.8f}"


if __name__ == "__main__":
    print(solve())
