"""Problem 329: Probability of a given sequence of prime/not-prime croaks from a randomly starting frog.
https://projecteuler.net/problem=329
Approach: Exact rational dynamic programming over the 500 squares, weighting by emission probabilities and moving to neighbours.
"""
from fractions import Fraction


def solve():
    n = 500
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(n**0.5) + 1):
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False
    sequence = "PPPPNNPPPNPPNPN"
    dp = [Fraction(1, n)] * (n + 1)
    for step, croak in enumerate(sequence):
        for i in range(1, n + 1):
            match = is_prime[i] == (croak == "P")
            dp[i] *= Fraction(2, 3) if match else Fraction(1, 3)
        if step == len(sequence) - 1:
            break
        new = [Fraction(0)] * (n + 1)
        for i in range(1, n + 1):
            if i == 1:
                new[2] += dp[i]
            elif i == n:
                new[n - 1] += dp[i]
            else:
                new[i - 1] += dp[i] / 2
                new[i + 1] += dp[i] / 2
        dp = new
    result = sum(dp[1:])
    return f"{result.numerator}/{result.denominator}"


if __name__ == "__main__":
    print(solve())
