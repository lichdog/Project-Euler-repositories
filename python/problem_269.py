"""Problem 269: Count numbers up to 10^16 whose digit polynomial has an integer root.
Approach: A root can only be 0 or -t for t=1..9.  Digit DP tracks the Horner
values at -1,...,-9 simultaneously, pruning values too large ever to return
to zero, and counts numbers ending in zero or with a zero Horner value.
Answer: 1311109198529286
"""
from collections import defaultdict

BOUNDS = [999] + [9 // (t - 1) + 1 for t in range(2, 10)]


def solve():
    dp = {tuple([0] * 9): 1}
    transitions = {}
    total = 1  # n = 10^16 itself, whose polynomial is x^16.
    for pos in range(16):
        ndp = defaultdict(int)
        digits = range(1, 10) if pos == 0 else range(10)
        for state, count in dp.items():
            if state not in transitions:
                transitions[state] = [
                    tuple(999 if value == 999 or (t >= 2 and abs(-t * value + d) > BOUNDS[i])
                          else -t * value + d
                          for i, (value, t) in enumerate(zip(state, range(1, 10))))
                    for d in range(10)
                ]
            for d in digits:
                new_state = transitions[state][d]
                if d == 0 or any(value == 0 for value in new_state):
                    total += count
                ndp[new_state] += count
        dp = ndp
    return total


if __name__ == "__main__":
    print(solve())
