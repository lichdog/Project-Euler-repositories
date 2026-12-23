"""Problem 649: Low-prime chessboard Nim, last 9 digits of M(10000019, 100).
https://projecteuler.net/problem=649
Approach: A coin's two coordinates are independent subtraction piles with
moves 2, 3, 5, 7, whose Grundy numbers are periodic with period 9:
0,0,1,1,2,2,3,3,4.  The whole position is losing iff the xor of the Grundy
numbers of all 200 coordinates is zero.  Counting coordinate values by
Grundy number on the board and running an xor-convolution DP over the 200
coordinates modulo 10^9 gives the number of losing arrangements; subtract
from all arrangements.
"""
from collections import Counter

MOD = 1_000_000_000
PATTERN = [0, 0, 1, 1, 2, 2, 3, 3, 4]


def m_value(n, c):
    cycles, rem = divmod(n, 9)
    counts = Counter()
    for value in PATTERN:
        counts[value] += cycles
    for i in range(rem):
        counts[PATTERN[i]] += 1
    dp = [0] * 8
    dp[0] = 1
    for _ in range(2 * c):
        ndp = [0] * 8
        for x in range(8):
            if dp[x]:
                for value, count in counts.items():
                    ndp[x ^ value] = (ndp[x ^ value] + dp[x] * count) % MOD
        dp = ndp
    total = pow(n, 2 * c, MOD)
    return (total - dp[0]) % MOD


def solve():
    return f"{m_value(10000019, 100):09d}"


if __name__ == "__main__":
    print(solve())
