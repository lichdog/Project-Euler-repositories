"""Problem 568: Leading digits of the difference between two reciprocal-game expectations.
https://projecteuler.net/problem=568
Approach: The difference simplifies exactly to H_n/2^n, whose decimal exponent and mantissa are evaluated with high-precision logarithms.
"""
from mpmath import mp

mp.dps = 50


def solve(n=123_456_789):
    harmonic = (
        mp.log(n)
        + mp.euler
        + 1 / (2 * n)
        - 1 / (12 * n**2)
        + 1 / (120 * n**4)
    )
    log10_d = mp.log10(harmonic) - n * mp.log10(2)
    mantissa = mp.power(10, log10_d - mp.floor(log10_d))
    return str(int(mantissa * 10**6))


if __name__ == "__main__":
    print(solve())
