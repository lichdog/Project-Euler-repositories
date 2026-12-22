"""Problem 141: Sum progressive perfect squares below 10^12.
Approach: Writing the geometric ratio as p/q in lowest terms forces n=p^3*q*s^2+q^2*s; enumerate coprime p>q and s, testing squares with a mod-16 filter.
Answer: 878454337159
"""
from math import gcd, isqrt
def solve():
    limit = 10 ** 12
    squares = set()
    for p in range(2, 10000):
        p_cubed = p * p * p
        max_q = min(p - 1, (limit - 1) // p_cubed)
        for q in range(1, max_q + 1):
            if gcd(p, q) > 1:
                continue
            a = p_cubed * q
            b = q * q
            n = a + b
            delta = 3 * a + b
            while n < limit:
                if n & 15 in (0, 1, 4, 9):
                    root = isqrt(n)
                    if root * root == n:
                        squares.add(n)
                n += delta
                delta += 2 * a
    return sum(squares)
if __name__ == "__main__":
    print(solve())
