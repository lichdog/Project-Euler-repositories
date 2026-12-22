"""Add the decimal digits of 2 raised to the power 1000.

Approach: Compute the exact power, then sum its decimal digits.
Answer: 1366
"""
def solve():
    return sum(int(ch) for ch in str(2 ** 1000))


if __name__ == "__main__":
    print(solve())
