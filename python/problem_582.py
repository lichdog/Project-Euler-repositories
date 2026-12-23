"""Problem 582: Count nearly isosceles 120-degree integer triangles with longest side at most 10^100.
https://projecteuler.net/problem=582
Approach: With side difference d = b-a (at most 100), the cosine rule becomes
X^2 - 3Y^2 = d^2 for X = 2c and Y = 2a+d. Every positive solution reduces by
the inverse unit map to a seed with 0 <= Y < d, so enumerating those seeds and
walking each orbit forward with the unit 2+sqrt(3) counts all triangles.
"""
from math import isqrt


def count_triangles(limit):
    total = 0
    for d in range(1, 101):
        for y0 in range(d):
            x2 = d * d + 3 * y0 * y0
            x = isqrt(x2)
            if x * x != x2:
                continue
            y = y0
            while x <= 2 * limit:
                if x % 2 == 0 and y > d and (y - d) % 2 == 0:
                    total += 1
                x, y = 2 * x + 3 * y, x + 2 * y
    return total


def solve():
    return count_triangles(10**100)


if __name__ == "__main__":
    print(solve())
