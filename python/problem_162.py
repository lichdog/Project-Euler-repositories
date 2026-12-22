"""Problem 162: Count hexadecimal numbers with at most sixteen digits that contain 0, 1 and A at least once.
Approach: Digit dynamic programming over length and a three-bit mask recording which required digits have appeared.
Answer: 3D58725572C62302
"""
def solve():
    dp = [0] * 8
    for d in range(1, 16):
        mask = (2 if d == 1 else 0) | (4 if d == 10 else 0)
        dp[mask] += 1
    total = 0
    for length in range(1, 17):
        if length > 1:
            new_dp = [0] * 8
            for mask, count in enumerate(dp):
                for d in range(16):
                    new_mask = mask | (1 if d == 0 else 0) | (2 if d == 1 else 0) | (4 if d == 10 else 0)
                    new_dp[new_mask] += count
            dp = new_dp
        total += dp[7]
    return format(total, "X")
if __name__ == "__main__":
    print(solve())
