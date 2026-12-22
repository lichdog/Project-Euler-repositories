"""Problem 267: Maximise the chance of reaching a billion pounds in 1000 coin tosses.
Approach: With h heads the best fixed betting fraction gives capital
(2h/1000)^h*(2(1000-h)/1000)^(1000-h); the smallest h reaching 10^9 is 602,
so the optimal probability is the binomial tail P(H>=602), rounded exactly.
Answer: 0.000000000059
"""
from math import comb, log10


def solve():
    heads = next(h for h in range(501, 1001)
                 if h * log10(2 * h / 1000)
                 + (1000 - h) * log10(2 * (1000 - h) / 1000) >= 9)
    numerator = sum(comb(1000, i) for i in range(heads, 1001))
    scaled = (2 * numerator * 10 ** 12 + 2 ** 1000) // (2 * 2 ** 1000)
    return f"0.{scaled:012d}"


if __name__ == "__main__":
    print(solve())
