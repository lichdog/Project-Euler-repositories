"""Value of D <= 1000 for which the minimal solution of x^2 - D y^2 = 1 has
the largest x.

Approach: for each non-square D, take the continued fraction of sqrt(D) and
evaluate the convergent that gives the fundamental Pell solution (end of the
first period if its length is even, end of the second if odd).
Answer: 661
"""
from math import isqrt


def minimal_x(d):
    a0 = isqrt(d)
    if a0 * a0 == d:
        return 0
    period = []
    m, denom, a = 0, 1, a0
    while True:
        m = denom * a - m
        denom = (d - m * m) // denom
        a = (a0 + m) // denom
        period.append(a)
        if a == 2 * a0:
            break
    terms = [a0] + (period[:-1] if len(period) % 2 == 0
                    else period + period[:-1])
    p_prev, p = 1, terms[0]
    for a in terms[1:]:
        p_prev, p = p, a * p + p_prev
    return p


def solve():
    return max(range(2, 1001), key=minimal_x)


if __name__ == "__main__":
    print(solve())
