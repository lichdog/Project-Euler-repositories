"""Problem 290: Count numbers below 10^18 whose digit sum equals the digit sum of 137 times the number.
Approach: Digit dynamic programming from the least significant digit, tracking the multiplication carry and the running difference of digit sums.
Answer: 20444710234716473
"""
import numpy as np

def solve():
    offset, width, max_carry = 200, 401, 200
    dp = [np.zeros(width, dtype=np.int64) for _ in range(max_carry)]
    dp[0][offset] = 1
    def step(dp, choices):
        ndp = [np.zeros(width, dtype=np.int64) for _ in range(max_carry)]
        for carry, arr in enumerate(dp):
            if not arr.any():
                continue
            for d in choices:
                total = 137 * d + carry
                shift = d - total % 10
                if shift >= 0:
                    ndp[total // 10][shift:] += arr[:width - shift]
                else:
                    ndp[total // 10][:width + shift] += arr[-shift:]
        return ndp
    for _ in range(18):
        dp = step(dp, range(10))
    for _ in range(10):
        if sum(arr.sum() for arr in dp[1:]) == 0:
            break
        dp = step(dp, [0])
    return int(dp[0][offset])

if __name__ == "__main__":
    print(solve())
