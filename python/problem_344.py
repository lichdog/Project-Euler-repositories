"""Problem 344: Winning configurations of the silver dollar game.
https://projecteuler.net/problem=344
Approach: For even c, losing positions are characterised by xor of even-indexed gaps (with the first gap incremented when the silver dollar is not second); count gap compositions by binary digit DP with carries.
"""
import math


def count_xor_zero(total_sum, total_gaps, relevant, mod=None):
    ways = []
    for t in range(total_gaps + 1):
        ways.append(sum(
            math.comb(relevant, a) * math.comb(total_gaps - relevant, t - a)
            for a in range(0, relevant + 1, 2)
            if 0 <= t - a <= total_gaps - relevant
        ))
    if mod:
        ways = [w % mod for w in ways]
    dp = [0] * 128
    dp[0] = 1
    for bit in range(31):
        target = (total_sum >> bit) & 1
        new = [0] * 128
        for carry, value in enumerate(dp):
            if not value:
                continue
            for t, way in enumerate(ways):
                if way and (t + carry - target) % 2 == 0:
                    nxt = (t + carry - target) // 2
                    new[nxt] += value * way
                    if mod:
                        new[nxt] %= mod
        dp = new
    return dp[0] % mod if mod else dp[0]


def winning(n, c, mod=None):
    # c is even in the cases used here.
    total = math.comb(n, c + 1) * (c + 1)
    gap_sum = n - c - 1
    relevant = c // 2 + 1
    losing_second = count_xor_zero(gap_sum, c + 2, relevant, mod)
    losing_later = (
        count_xor_zero(gap_sum + 1, c + 2, relevant, mod)
        - count_xor_zero(gap_sum + 1, c + 1, relevant - 1, mod)
    )
    losing = losing_second + (c - 1) * losing_later
    result = total - losing
    return result % mod if mod else result


def solve():
    return winning(1_000_000, 100, mod=1_000_036_000_099)


if __name__ == "__main__":
    print(solve())
