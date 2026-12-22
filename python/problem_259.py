"""Problem 259: Sum the positive integers reachable from the digits 1 to 9 in order.
Approach: Interval dynamic programming over digit substrings, storing every
reachable value as a reduced numerator/denominator pair and combining splits
with the four arithmetic operations.
Answer: 20101196798
"""
from math import gcd


def solve():
    digits = list(range(1, 10))
    sets = {}
    for i in range(9):
        value = 0
        for j in range(i, 9):
            value = value * 10 + digits[j]
            sets[i, j + 1] = {(value, 1)}
    for length in range(2, 10):
        for i in range(10 - length):
            j = i + length
            result = set(sets[i, j])
            for k in range(i + 1, j):
                for an, ad in sets[i, k]:
                    for bn, bd in sets[k, j]:
                        denom = ad * bd
                        x, y = an * bd, bn * ad
                        for numerator in (x + y, x - y, an * bn):
                            g = gcd(numerator, denom)
                            result.add((numerator // g, denom // g))
                        if bn:
                            numerator, dd = an * bd, ad * bn
                            if dd < 0:
                                numerator, dd = -numerator, -dd
                            g = gcd(numerator, dd)
                            result.add((numerator // g, dd // g))
            sets[i, j] = result
    return sum(n for n, d in sets[0, 9] if d == 1 and n > 0)


if __name__ == "__main__":
    print(solve())
