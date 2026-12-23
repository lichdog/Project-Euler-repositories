"""Problem 510: Sum of radii of integer tangent-circle triples with r_B <= 10^9.
https://projecteuler.net/problem=510
Approach: 1/sqrt(r_C) = 1/sqrt(r_A) + 1/sqrt(r_B) parametrises primitive solutions as r_A = k a^2 (a+b)^2, r_B = k b^2 (a+b)^2, r_C = k a^2 b^2 with coprime a <= b; sum over k in closed form.
"""
from math import gcd, isqrt


def S(n):
    total = 0
    limit = isqrt(n)
    b = 1
    # b(a+b) <= sqrt(n) with a >= 1 forces b^2 < sqrt(n).
    while b * b < limit:
        for a in range(1, b + 1):
            if gcd(a, b) != 1:
                continue
            denom = b * b * (a + b) ** 2
            if denom > n:
                continue
            kmax = n // denom
            base = a * a * (a + b) ** 2 + b * b * (a + b) ** 2 + a * a * b * b
            total += base * kmax * (kmax + 1) // 2
        b += 1
    return total


def solve(n=10**9):
    return S(n)


if __name__ == "__main__":
    print(solve())
