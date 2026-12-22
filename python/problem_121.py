"""Problem 121: Find the maximum prize fund for the fifteen-turn disc game that still leaves the bank in profit.
Approach: DP for the polynomial whose coefficients weight each number of blue discs; the fund is the floor of the reciprocal win probability.
Answer: 2269
"""
import math


def solve():
    # On turn t the blue disc is drawn with probability 1/(t+1) and a red
    # with probability t/(t+1), so track prod(t + x) over t = 1..15.
    coefficients = [1]
    for t in range(1, 16):
        new = [0] * (len(coefficients) + 1)
        for i, coefficient in enumerate(coefficients):
            new[i] += coefficient * t
            new[i + 1] += coefficient
        coefficients = new
    winning = sum(coefficients[8:])
    return math.factorial(16) // winning


if __name__ == "__main__":
    print(solve())
