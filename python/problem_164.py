"""Problem 164: Count 20-digit numbers in which no three consecutive digits sum to more than 9.
Approach: Digit dynamic programming with the previous two digits as state.
Answer: 378158756814587
"""
def solve():
    dp = {(a, b): 1 for a in range(1, 10) for b in range(10) if a + b <= 9}
    for _ in range(2, 20):
        new_dp = {}
        for (a, b), count in dp.items():
            for c in range(10 - a - b):
                key = (b, c)
                new_dp[key] = new_dp.get(key, 0) + count
        dp = new_dp
    return sum(dp.values())
if __name__ == "__main__":
    print(solve())
