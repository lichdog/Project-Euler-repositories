"""Problem 948: Count length-60 L/R words where the first player wins whichever side starts.
Approach: Classify words by prefix/suffix balances: Left-dominant words are exactly those with every
prefix having more L than R, Right-dominant words are the symmetric suffix condition, and
second-player-always words are exactly primitive Dyck words; all other words are first-player wins.
Hence subtract twice the ballot count and the Catalan count from 2^60.
Answer: 1033654680825334184
Link: https://projecteuler.net/problem=948
"""
from math import comb


def solve():
    n = 60
    left_dominant = comb(n - 1, (n - 1) // 2)
    # Primitive Dyck words of length 60 are counted by Catalan(29).
    second_always = comb(58, 29) - comb(58, 30)
    return (1 << n) - 2 * left_dominant - second_always


if __name__ == "__main__":
    print(solve())
