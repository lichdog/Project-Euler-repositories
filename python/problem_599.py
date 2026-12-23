"""Problem 599: Essentially distinct colourings of a 2x2x2 Rubik's cube with 10 colours.
https://projecteuler.net/problem=599
Approach: Burnside's lemma over the cube group. A move is a permutation of
the 8 corner cubelets plus twists summing to zero mod 3. On a permutation
cycle, the 3 stickers per cubelet form either 3 facelet cycles (total twist
0) or one long cycle, and twist sums are uniform, so the Burnside sum
collapses to a sum over cycle counts of permutations of 8, weighted by
unsigned Stirling numbers of the first kind.
"""
from math import factorial


def colourings(colours):
    # Unsigned Stirling numbers of the first kind for 8 elements.
    stirling = [0] * 9
    stirling[0] = 1
    for i in range(1, 9):
        nxt = [0] * 9
        for k in range(1, i + 1):
            nxt[k] = stirling[k - 1] + (i - 1) * stirling[k]
        stirling = nxt
    a = (colours**3 + 2 * colours) // 3
    b = (colours**3 - colours) // 3
    total = sum(stirling[c] * (a**c + 2 * b**c) for c in range(9))
    return total // factorial(8)


def solve():
    return colourings(10)


if __name__ == "__main__":
    print(solve())
