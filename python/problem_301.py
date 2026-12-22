"""Problem 301: Count n <= 2^30 with n xor 2n xor 3n = 0. https://projecteuler.net/problem=301
Approach: The xor condition is equivalent to n and 2n having no common set bit, i.e. the binary expansion of n has no adjacent ones; count such n with a digit DP over the bits of the bound.
Answer: 2178309
"""
from functools import lru_cache

def solve():
    bits = bin(2 ** 30)[2:]

    @lru_cache(maxsize=None)
    def dp(i, tight, prev_one):
        if i == len(bits):
            return 1
        total = 0
        for b in (0, 1):
            if prev_one and b:
                continue
            if tight and b > int(bits[i]):
                continue
            total += dp(i + 1, tight and b == int(bits[i]), b)
        return total

    return dp(0, True, False) - 1  # exclude n = 0

if __name__ == "__main__":
    print(solve())
