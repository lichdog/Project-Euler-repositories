"""Problem 436: Probability that the second player wins the unfair uniform-sum wager, to 10 decimal places.
https://projecteuler.net/problem=436
Approach: Renewal density e^s for partial sums below 1 gives the joint density of the first player's last draw and overshoot; integrating out the pre-last sum in closed form leaves a one-dimensional integral over the overshoot, evaluated in high precision.
"""
from mpmath import mp, mpf, exp, quad

mp.dps = 50

def _inner(u):
    # Integral over s (sum before first player's last draw) of
    # e^s * P(second player's last draw exceeds 1 + u - s), for overshoot u.
    if u < mpf(1) / 2:
        return 2 * exp(1) - u * exp(2 - u) - (exp(2 - 2 * u) + exp(2 * u)) / 2
    return exp(1) - u * exp(2 - u)

def solve():
    value = quad(_inner, [0, mpf(1) / 2, 1])
    return f"{float(value):.10f}"

if __name__ == "__main__":
    print(solve())
