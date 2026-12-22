"""Problem 169: Count ways to write 10^25 as a sum of powers of two, using each power at most twice.
Approach: Memoised recurrence splitting on whether the lowest power is used, halving the number at each step.
Answer: 178653872807
"""
from functools import lru_cache
def solve():
    @lru_cache(maxsize=None)
    def ways(n):
        if n < 2:
            return 1
        if n % 2:
            return ways(n // 2)
        return ways(n // 2) + ways(n // 2 - 1)
    return ways(10 ** 25)
if __name__ == "__main__":
    print(solve())
