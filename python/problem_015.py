"""Count monotone routes across a 20 by 20 grid moving only right or down.

Approach: Each route is a choice of which 20 of the 40 moves go right, so a binomial coefficient.
Answer: 137846528820
"""
from math import comb

def solve():
    return comb(40, 20)


if __name__ == "__main__":
    print(solve())
