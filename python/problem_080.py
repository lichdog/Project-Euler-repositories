"""Problem 80: Sum the first 100 decimal digits of irrational square roots up to 100.
Approach: Exact integer square root of n scaled by 10^198 gives the needed digits.
Answer: 40886
"""
from math import isqrt
def solve():
    total = 0
    scale = 10 ** 198
    for n in range(1, 101):
        root = isqrt(n)
        if root * root == n:
            continue
        total += sum(map(int, str(isqrt(n * scale))[:100]))
    return total
if __name__ == "__main__":
    print(solve())
