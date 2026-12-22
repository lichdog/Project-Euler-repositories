"""Problem 183: Sum signed N from 5 to 10000 according to whether the maximum product of parts of N is a terminating decimal.
Approach: The optimal number of parts is the integer nearest N/e; the maximum product (N/k)^k terminates exactly when k/gcd(N,k) has no prime factors other than 2 and 5.
Answer: 48861552
"""
import math
from math import gcd

def solve():
    total = 0
    for n in range(5, 10001):
        k = max(1, round(n / math.e))
        # check the neighbouring part counts as well
        k = max((k - 1, k, k + 1), key=lambda t: t * math.log(n / t) if t >= 1 else -1)
        d = k // gcd(n, k)
        while d % 2 == 0:
            d //= 2
        while d % 5 == 0:
            d //= 5
        total += -n if d == 1 else n
    return total
if __name__ == "__main__":
    print(solve())
