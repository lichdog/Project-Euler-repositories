"""Add the even Fibonacci terms that do not exceed four million.

Approach: Generate terms iteratively, keeping only the previous two values.
Answer: 4613732
"""
def solve():
    a, b, total = 1, 2, 0
    while b <= 4_000_000:
        if b % 2 == 0:
            total += b
        a, b = b, a + b
    return total


if __name__ == "__main__":
    print(solve())
