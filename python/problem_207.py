"""Problem 207: Find the smallest m for which the proportion of perfect integer partition equations with k <= m drops below 1/12345.
Approach: Writing x = 2^t, the equations are k = x(x - 1) for integers x >= 2, perfect exactly when x is a power of two; for j perfect equations the proportion first drops below the bound at the (12345j + 1)-th equation, so scan j until that point lies before the next power of two.
Answer: 44043947822
"""
def solve():
    j = 1
    while True:
        x = 12345 * j + 2  # x - 1 equations up to k = x(x - 1), of which j perfect
        if 2 ** j <= x < 2 ** (j + 1):
            return x * (x - 1)
        j += 1
if __name__ == "__main__":
    print(solve())
