"""Problem 151: Find the expected number of batches, excluding first and last, that start with a single sheet in the envelope.
Approach: Exact dynamic programming over the counts of A2-A5 sheets, weighting each possible draw by its probability.
Answer: 0.464399
"""
from fractions import Fraction
from functools import lru_cache
def solve():
    @lru_cache(maxsize=None)
    def expected(state):
        if state == (0, 0, 0, 1):
            return Fraction(0)
        total = sum(state)
        result = Fraction(1) if total == 1 else Fraction(0)
        for i, count in enumerate(state):
            if count:
                nxt = list(state)
                nxt[i] -= 1
                for j in range(i + 1, 4):
                    nxt[j] += 1
                result += Fraction(count, total) * expected(tuple(nxt))
        return result
    return f"{float(expected((1, 1, 1, 1))):.6f}"
if __name__ == "__main__":
    print(solve())
