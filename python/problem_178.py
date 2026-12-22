"""Problem 178: Count pandigital step numbers below 10^40, where adjacent digits differ by one.
Approach: Dynamic programming over length, last digit and the set of digits used so far, summing the states whose mask covers all ten digits.
Answer: 126461847755
"""
def solve():
    # dp[last_digit][mask]
    dp = [[0] * 1024 for _ in range(10)]
    for d in range(1, 10):
        dp[d][1 << d] = 1
    total = 0
    for _length in range(1, 41):
        total += sum(dp[d][1023] for d in range(10))
        ndp = [[0] * 1024 for _ in range(10)]
        for d in range(10):
            for mask, count in enumerate(dp[d]):
                if not count:
                    continue
                for nd in (d - 1, d + 1):
                    if 0 <= nd <= 9:
                        ndp[nd][mask | (1 << nd)] += count
        dp = ndp
    return total
if __name__ == "__main__":
    print(solve())
