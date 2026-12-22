"""Problem 158: Find the maximum, over string lengths up to 26, of the number of distinct-letter strings with exactly one ascent.
Approach: Choose the letters, then use the Eulerian count 2^n - n - 1 for permutations of n distinct letters with exactly one ascent.
Answer: 409511334375
"""
from math import comb
def solve():
    return max(comb(26, n) * (2 ** n - n - 1) for n in range(1, 27))
if __name__ == "__main__":
    print(solve())
