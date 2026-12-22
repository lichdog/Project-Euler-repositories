"""Problem 191: Count prize strings of length 30 over absent, late and on-time with at most one late and no three consecutive absences.
Approach: Dynamic programming over days, whether a late has been used, and the current run of absences.
Answer: 1918080160
"""
def solve():
    # dp[late_used][absence_run]
    dp = [[1, 0, 0], [0, 0, 0]]
    for _ in range(30):
        ndp = [[0, 0, 0], [0, 0, 0]]
        for late in range(2):
            for run in range(3):
                count = dp[late][run]
                if not count:
                    continue
                ndp[late][0] += count          # on time
                if run < 2:
                    ndp[late][run + 1] += count  # absent
                if not late:
                    ndp[1][0] += count           # late
        dp = ndp
    return sum(sum(row) for row in dp)
if __name__ == "__main__":
    print(solve())
