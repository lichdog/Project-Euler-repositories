"""Find the biggest prime divisor of 600851475143.

Approach: Trial-divide by increasing candidates, shrinking the remaining value; the last factor left is prime.
Answer: 6857
"""
def solve():
    n = 600851475143
    factor = 2
    while factor * factor <= n:
        while n % factor == 0:
            n //= factor
        factor += 1 if factor == 2 else 2
    return n


if __name__ == "__main__":
    print(solve())
