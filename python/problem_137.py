"""Problem 137: Find the fifteenth Fibonacci golden nugget.
Approach: Rationality forces the input to be a ratio of consecutive Fibonacci numbers, and the nuggets are F(2k)*F(2k+1); iterate to k=15.
Answer: 1120149658760
"""
def solve():
    a, b = 0, 1  # F(0), F(1)
    for _ in range(30):
        a, b = b, a + b
    return a * b  # F(30) * F(31)
if __name__ == "__main__":
    print(solve())
