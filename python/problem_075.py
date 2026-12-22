"""Count perimeters up to 1,500,000 formed by exactly one integer right
triangle.

Approach: generate primitive triples via Euclid's formula (coprime m > n of
opposite parity, perimeter 2m(m+n)) and tally every multiple of each
primitive perimeter.
Answer: 161667
"""
from math import gcd


def solve():
    limit = 1_500_000
    counts = bytearray(limit + 1)
    m = 2
    while 2 * m * (m + 1) <= limit:
        for n in range(1, m):
            if (m - n) % 2 == 0 or gcd(m, n) != 1:
                continue
            perimeter = 2 * m * (m + n)
            if perimeter > limit:
                continue
            for multiple in range(perimeter, limit + 1, perimeter):
                if counts[multiple] < 2:
                    counts[multiple] += 1
        m += 1
    return counts.count(1)


if __name__ == "__main__":
    print(solve())
