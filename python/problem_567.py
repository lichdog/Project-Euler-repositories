"""Problem 567: Sum of expected winnings in two reciprocal games.
https://projecteuler.net/problem=567
Approach: The two expectations differ by H_n/2^n and the second is sum_k 1/(k 2^(n-k)); summing over n swaps the order of summation and leaves 4H_m - 2 log 2 minus a tiny explicit tail.
"""
from mpmath import mp

mp.dps = 50


def harmonic(m):
    return (
        mp.log(m)
        + mp.euler
        + 1 / (2 * m)
        - 1 / (12 * m**2)
        + 1 / (120 * m**4)
        - 1 / (252 * m**6)
    )


def solve(m=123_456_789):
    # S(m) = 4H_m - sum_{i>=0} 2/((m-i)2^i) - sum_{n<=m} H_n/2^n,
    # and the last sum is 2 log 2 up to a negligible tail.
    epsilon = mp.fsum(
        [2 / ((m - i) * mp.power(2, i)) for i in range(min(200, m))]
    )
    if m < 1000:
        h = mp.fsum([mp.mpf(1) / i for i in range(1, m + 1)])
        h_n = mp.mpf(0)
        sum_h = mp.mpf(0)
        for n in range(1, m + 1):
            h_n += mp.mpf(1) / n
            sum_h += h_n / mp.power(2, n)
        total = 4 * h - epsilon - sum_h
    else:
        total = 4 * harmonic(m) - 2 * mp.log(2) - epsilon
    return f"{float(total):.8f}"


if __name__ == "__main__":
    print(solve())
