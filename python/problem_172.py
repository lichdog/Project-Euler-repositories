"""Problem 172: Count 18-digit numbers in which no digit occurs more than three times.
Approach: Count digit strings by choosing how many positions each digit occupies, then subtract those with a leading zero.
Answer: 227485267000992000
"""
from math import comb
def solve():
    def count_strings(length, max_counts):
        dp = [0] * (length + 1)
        dp[0] = 1
        for max_count in max_counts:
            new_dp = [0] * (length + 1)
            for used, ways in enumerate(dp):
                if ways:
                    for chosen in range(min(max_count, length - used) + 1):
                        new_dp[used + chosen] += ways * comb(used + chosen, chosen)
            dp = new_dp
        return dp[length]
    return count_strings(18, [3] * 10) - count_strings(17, [2] + [3] * 9)
if __name__ == "__main__":
    print(solve())
