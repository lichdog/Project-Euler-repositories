"""Problem 113: Count the non-bouncy positive integers below a googol.
Approach: Digit DP over one hundred positions tracking the last digit and whether the number can still be non-decreasing or non-increasing.
Answer: 51161058134250
"""
from collections import defaultdict


def solve():
    # State: (started, last digit, can still rise, can still fall).
    states = {(False, 0, True, True): 1}
    for _ in range(100):
        new_states = defaultdict(int)
        for (started, last, rising, falling), ways in states.items():
            for digit in range(10):
                if not started and digit == 0:
                    new_states[(False, 0, True, True)] += ways
                elif not started:
                    new_states[(True, digit, True, True)] += ways
                else:
                    new_rising = rising and digit >= last
                    new_falling = falling and digit <= last
                    if new_rising or new_falling:
                        new_states[(True, digit, new_rising, new_falling)] += ways
        states = new_states
    return sum(ways for (started, *_), ways in states.items() if started)


if __name__ == "__main__":
    print(solve())
