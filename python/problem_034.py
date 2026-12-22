"""Problem 34: Sum numbers equal to the sum of the factorials of their digits.
Approach: Seven digits bound the search at 7*9!; test candidates with precomputed digit factorials and early exit.
Answer: 40730
"""
from math import factorial

def solve():
    facts = [factorial(d) for d in range(10)]
    total = 0
    for n in range(10, 7 * facts[9] + 1):
        s, m = 0, n
        while m:
            s += facts[m % 10]
            if s > n:
                break
            m //= 10
        if s == n:
            total += n
    return total

if __name__ == "__main__":
    print(solve())
