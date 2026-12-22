"""Problem 369: Count card hands containing a Badugi subset.
https://projecteuler.net/problem=369
Approach: Process ranks one at a time, keeping the family of suit subsets
that can be matched to distinct ranks seen so far.  Hands where all four
suits are matchable are exactly those containing a Badugi.
"""
import math
from collections import defaultdict


def solve():
    # State: bitmask over the 16 suit subsets, bit S set if S is matchable.
    # Initially only the empty set is matchable.
    dp = {1: [0] * 14}
    dp[1][0] = 1
    for _rank in range(13):
        new_dp = defaultdict(lambda: [0] * 14)
        for state, counts in dp.items():
            matchable = [s for s in range(16) if state >> s & 1]
            for mask in range(16):
                new_state = state
                for s in matchable:
                    for suit in range(4):
                        if mask >> suit & 1 and not (s >> suit & 1):
                            new_state |= 1 << (s | (1 << suit))
                add = bin(mask).count("1")
                target = new_dp[new_state]
                for n in range(14 - add):
                    if counts[n]:
                        target[n + add] += counts[n]
        dp = new_dp
    total = 0
    for n in range(4, 14):
        badugi = sum(counts[n] for state, counts in dp.items()
                     if state >> 15 & 1)
        total += badugi
    return total


if __name__ == "__main__":
    print(solve())
