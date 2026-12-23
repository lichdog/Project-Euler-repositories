"""Problem 991: Sum of a+b+c over positive integer triples satisfying a/(b+c)+b/(c+a)+c/(a+c)=4 with a+b+c<=10^7.
Approach: With s=a+b+c, x=b+c, y=a+c the equation becomes s/x + x/y = 5. Writing x/y=m/n in lowest terms forces x=m*n*d, y=n^2*d, s=m*(5n-m)*d for some d>=1, with a,b,c recovered from m,n,d; positivity restricts m/n to two narrow intervals. Summing s over all valid (m,n,d) is then a short loop.
Answer: 23871972654940
Link: https://projecteuler.net/problem=991
"""
from math import gcd, isqrt

def total(limit):
    ans = 0
    # s0 = m*(5n-m) > n^2 for valid (m,n), so n < sqrt(limit) suffices
    # (n = isqrt(limit) included for safety).
    for n in range(1, isqrt(limit) + 1):
        # m/n in ((5-sqrt(21))/2, 2-sqrt(3)) or (2+sqrt(3), 4);
        # widen the integer ranges slightly and filter exactly below.
        ranges = [(int(0.20 * n) - 1, int(0.27 * n) + 2),
                  (int(3.73 * n) - 1, 4 * n - 1)]
        for lo, hi in ranges:
            for m in range(max(1, lo), hi + 1):
                if gcd(m, n) != 1:
                    continue
                a = m * (4 * n - m)
                b = -m * m + 5 * m * n - n * n
                c = m * m - 4 * m * n + n * n
                if a <= 0 or b <= 0 or c <= 0:
                    continue
                s0 = m * (5 * n - m)
                if s0 > limit:
                    continue
                d_max = limit // s0
                ans += s0 * d_max * (d_max + 1) // 2
    return ans

def solve():
    return total(10 ** 7)

if __name__ == "__main__":
    print(solve())
