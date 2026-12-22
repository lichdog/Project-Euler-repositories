"""Problem 240: Count the outcomes of rolling twenty twelve-sided dice where the ten highest dice sum to 70.
Approach: Process face values from high to low, tracking dice used, dice taken into the top ten, and their sum; choosing c dice of the current face contributes a binomial coefficient.
Answer: 7448717393364181966
"""
import math
from collections import defaultdict

def solve():
    # State: (dice used, dice in top ten, top-ten sum).
    states = {(0, 0, 0): 1}
    for face in range(12, 0, -1):
        nxt = defaultdict(int)
        for (used, taken, total), ways in states.items():
            for count in range(20 - used + 1):
                newly_taken = min(count, 10 - taken)
                state = (used + count, taken + newly_taken,
                         total + face * newly_taken)
                nxt[state] += ways * math.comb(20 - used, count)
        states = nxt
    return states[(20, 10, 70)]

if __name__ == "__main__":
    print(solve())
