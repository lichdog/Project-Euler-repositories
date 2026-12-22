"""Problem 327: Minimum security cards needed to pass through a sequence of rooms with limited carrying capacity.
https://projecteuler.net/problem=327
Approach: Work backwards across doors; delivering D cards through one door needs D+1 cards if that fits in one trip, otherwise enough round trips each netting C-2 delivered cards.
"""
import math


def cards(C, R):
    delivered = 0
    for _ in range(R + 1):
        if delivered + 1 <= C:
            delivered += 1
        else:
            trips = 1 + math.ceil((delivered - (C - 1)) / (C - 2))
            delivered += 2 * trips - 1
    return delivered


def solve():
    return sum(cards(C, 30) for C in range(3, 41))


if __name__ == "__main__":
    print(solve())
