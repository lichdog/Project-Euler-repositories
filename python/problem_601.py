"""Problem 601: Sum over i=1..31 of the count of n below 4^i whose
divisibility streak is exactly i.
https://projecteuler.net/problem=601
Approach: streak(n) >= s exactly when n-1 is a multiple of lcm(1..s),
so streak(n) = s counts multiples of lcm(1..s) below N-1 that are not
multiples of lcm(1..s+1).
"""
import math


def count_streak(s, bound):
    """P(s, bound): n with 1 < n < bound and streak(n) = s."""
    low = math.lcm(*range(1, s + 1))
    high = math.lcm(low, s + 1)
    return (bound - 2) // low - (bound - 2) // high


def solve():
    return sum(count_streak(i, 4 ** i) for i in range(1, 32))


if __name__ == "__main__":
    print(solve())
