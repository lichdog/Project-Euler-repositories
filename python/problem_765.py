"""
Project Euler 765: Trillionaire
https://projecteuler.net/problem=765

Maximum probability of turning 1 gram of gold into at least 10^12
grams in 1000 favourable betting rounds, rounded to 10 decimals.

Approach: change to the risk-neutral measure Q under which each round
is won with probability 1/2.  Wealth is then a martingale, and every
non-negative final wealth with Q-expectation 1 is attainable, so the
problem becomes: choose an event A maximising its probability under
the true measure (win probability 0.6) subject to Q(A) <= 10^-12.
The likelihood ratio depends only on the number of wins and increases
with it, so the optimal event consists of all paths with at least
612 wins plus as many paths with exactly 611 wins as the budget
floor(2^1000 / 10^12) allows.  The probability is then an exact
rational number, evaluated with Decimal arithmetic.

Answer: 0.2429251641
"""

from decimal import Decimal, getcontext
from math import comb

ROUNDS = 1000
TARGET = 10**12


def solve() -> str:
    budget = (1 << ROUNDS) // TARGET  # number of paths affordable under Q
    used = 0
    threshold = ROUNDS
    while used + comb(ROUNDS, threshold) <= budget:
        used += comb(ROUNDS, threshold)
        threshold -= 1
    # All paths with > threshold wins, plus (budget-used) paths with
    # exactly `threshold` wins.
    numerator = sum(
        comb(ROUNDS, w) * 3**w * 2 ** (ROUNDS - w)
        for w in range(threshold + 1, ROUNDS + 1)
    )
    numerator += (budget - used) * 3**threshold * 2 ** (ROUNDS - threshold)
    getcontext().prec = 50
    probability = Decimal(numerator) / Decimal(5**ROUNDS)
    answer = f"{probability:.10f}"
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
