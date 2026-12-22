"""Find the index of the first Fibonacci term with a thousand digits.

Approach: Iterate the sequence keeping the last two terms until one reaches 10**999.
Answer: 4782
"""
def solve():
    a, b, index = 1, 1, 2  # F(1) = F(2) = 1
    threshold = 10 ** 999
    while b < threshold:
        a, b = b, a + b
        index += 1
    return index


if __name__ == "__main__":
    print(solve())
