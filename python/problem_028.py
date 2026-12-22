"""Problem 28: Sum both diagonals of a 1001 by 1001 number spiral.
Approach: For each odd side length k, the four corners sum to 4k^2 - 6k + 6; add the centre 1.
Answer: 669171001
"""

def solve():
    return 1 + sum(4 * k * k - 6 * k + 6 for k in range(3, 1002, 2))

if __name__ == "__main__":
    print(solve())
