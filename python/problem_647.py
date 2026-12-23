"""Problem 647: Linear transformations of polygonal numbers.
https://projecteuler.net/problem=647
Approach: For odd k put s = k-2.  Completing the square in the k-gonal
formula shows A*P+B is always k-gonal only if A is a square r^2 and
8sB = (A-1)(s-2)^2; the congruence for the new index then forces
r = 1 + 2sv for some v >= 1.  Hence the pairs are exactly
A = (1+2sv)^2, B = v(1+sv)(s-2)^2/2 over odd s >= 1, v >= 1.  For each s
the admissible v form an initial interval, and the sums of A+B over it are
cubic polynomials in its endpoint.
"""
import math


def total(n):
    result = 0
    s = 1
    while True:
        # Smallest B for this s (v = 1) grows like s^3/2; stop past the bound.
        if s > 3 and (1 + s) * (s - 2) ** 2 // 2 > n:
            break
        # Largest v with A <= n and B <= n, by binary search.
        lo, hi = 0, int(math.isqrt(n)) + 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            a = (1 + 2 * s * mid) ** 2
            b = mid * (1 + s * mid) * (s - 2) ** 2 // 2
            if a <= n and b <= n:
                lo = mid
            else:
                hi = mid - 1
        v = lo
        if v > 0:
            sum_a = v + 4 * s * (v * (v + 1) // 2) + 4 * s * s * (
                v * (v + 1) * (2 * v + 1) // 6
            )
            sum_b = (s - 2) ** 2 * (
                v * (v + 1) // 2 + s * (v * (v + 1) * (2 * v + 1) // 6)
            ) // 2
            result += sum_a + sum_b
        s += 2
    return result


def solve():
    return total(10**12)


if __name__ == "__main__":
    print(solve())
