"""Compare the square of the sum of 1..100 with the sum of their squares.

Approach: Use the closed forms for the sum and the sum of squares.
Answer: 25164150
"""
def solve():
    n = 100
    total = n * (n + 1) // 2
    squares = n * (n + 1) * (2 * n + 1) // 6
    return total * total - squares


if __name__ == "__main__":
    print(solve())
