"""Problem 683: The Chase II.
https://projecteuler.net/problem=683
Approach: By linearity the expected pot is a sum over rounds with m players.
In a round the two dice make independent walks on a cycle of length m; only
their difference matters, a walk whose step distribution has Fourier
eigenvalues lambda_k = ((1 + 2 cos(2 pi k / m)) / 3)^2. For a uniform
starting difference the expected squared hitting time of 0 equals
2 * sum_{k>=1} 1 / (1 - lambda_k)^2 (spectral expansion of the Green
function); solving the Poisson equations for the first two moments of the
hitting time spectrally gives, with S1 = sum 1/(1-lambda_k) and
S2 = sum 1/(1-lambda_k)^2, an expected payment of 2*S2 + 2*S1^2 - S1 per
round. Summing over m = 2..500 gives G(500); 1 - lambda is evaluated in
the stable form (1 - phi)(1 + phi) with 1 - phi = 4 sin^2(theta/2) / 3.
"""

import math


def expected_pot(n):
    total = 0.0
    for m in range(2, n + 1):
        s1 = 0.0
        s2 = 0.0
        for k in range(1, m):
            theta = 2.0 * math.pi * k / m
            phi = (1.0 + 2.0 * math.cos(theta)) / 3.0
            one_minus_phi = 4.0 * math.sin(theta / 2.0) ** 2 / 3.0
            one_minus_lambda = one_minus_phi * (1.0 + phi)
            s1 += 1.0 / one_minus_lambda
            s2 += 1.0 / (one_minus_lambda * one_minus_lambda)
        total += 2.0 * s2 + 2.0 * s1 * s1 - s1
    return total


def solve():
    value = expected_pot(500)
    exponent = math.floor(math.log10(value))
    mantissa = value / 10.0**exponent
    return f"{mantissa:.8f}e{exponent}"


if __name__ == "__main__":
    print(solve())
