"""Problem 181: Count the ways to group 60 black and 40 white objects into mixed groups.
Approach: Unbounded knapsack over group types (i black, j white): for each type, extend existing groupings by one more group of that type, counting each multiset of groups once.
Answer: 83735848679360680
"""
def solve():
    dp = [[0] * 41 for _ in range(61)]
    dp[0][0] = 1
    for i in range(61):
        for j in range(41):
            if i == 0 and j == 0:
                continue
            for b in range(i, 61):
                row, prev = dp[b], dp[b - i]
                for w in range(j, 41):
                    row[w] += prev[w - j]
    return dp[60][40]
if __name__ == "__main__":
    print(solve())
