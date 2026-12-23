"""
Project Euler 744: What? Where? When?
https://projecteuler.net/problem=744

Probability that a first-to-n points contest (success probability p)
finishes before a single red card, hidden uniformly among 2n+1
envelopes, is turned up; evaluate at n = 10^11, p = 0.4999.

Approach: if T is the number of questions needed for one side to
reach n points and the red card sits in a uniform position, the game
ends normally with probability (2n+1 - E[T]) / (2n+1).  For moderate
n, E[T] is summed exactly from the two negative-binomial terminal
distributions (used to check the given values).  At n = 10^11 with
p = 0.4999 the viewers win except with probability exp(-c n) for a
positive constant c (a large-deviation bound), so E[T] equals the
negative-binomial mean n / 0.5001 up to an error far below 10^-100,
which is more than enough for ten decimal places.

Answer: 0.0001999600
"""

from decimal import Decimal, getcontext


def expected_questions(n: int, p: float) -> float:
    """Exact E[T] by recurrence on the terminal probabilities."""
    q = 1.0 - p
    # A_m = C(n+m-1, m) p^m q^n  (viewers reach n with m expert points)
    # B_m = C(n+m-1, m) q^m p^n  (expert reaches n with m viewer points)
    # Track logarithms so the tiny initial terms do not underflow.
    from math import exp, log

    log_a = n * log(q)
    log_b = n * log(p)
    total = 0.0
    for m in range(n):
        prob = (exp(log_a) if log_a > -700 else 0.0) + (
            exp(log_b) if log_b > -700 else 0.0
        )
        total += (n + m) * prob
        step = log(n + m) - log(m + 1)
        log_a += step + log(p)
        log_b += step + log(q)
    return total


def f_exact(n: int, p: float) -> float:
    return (2 * n + 1 - expected_questions(n, p)) / (2 * n + 1)


def solve() -> str:
    assert f"{f_exact(6, 0.5):.10f}" == "0.2851562500"
    assert f"{f_exact(10, 3 / 7):.10f}" == "0.2330040743"
    assert f"{f_exact(10 ** 4, 0.3):.10f}" == "0.2857499982"

    getcontext().prec = 50
    n = Decimal(10) ** 11
    q = Decimal("0.5001")
    value = (2 * n + 1 - n / q) / (2 * n + 1)
    answer = f"{value:.10f}"
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
