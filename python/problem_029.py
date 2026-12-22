"""Problem 29: Count distinct values of a^b for 2 <= a, b <= 100.
Approach: Build the set of exact integer powers and count it.
Answer: 9183
"""

def solve():
    return len({a ** b for a in range(2, 101) for b in range(2, 101)})

if __name__ == "__main__":
    print(solve())
