"""Problem 76: Count ways to write 100 as a sum of at least two positive integers.
Approach: Coin-change DP with parts 1..99 counting combinations that total 100.
Answer: 190569291
"""
def solve():
    ways = [0] * 101
    ways[0] = 1
    for part in range(1, 100):
        for total in range(part, 101):
            ways[total] += ways[total - part]
    return ways[100]
if __name__ == "__main__":
    print(solve())
