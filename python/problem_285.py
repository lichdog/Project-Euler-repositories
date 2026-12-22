"""Problem 285: Expected total score over 100000 rounds of a rounding game with uniform random points.
Approach: Each round's score probability is the area of an annulus clipped to a square, divided by k; the disc-area formula is differenced in a numerically stable form and summed.
Answer: 157055.80999
"""
import math

def solve():
    terms = []
    for k in range(1, 100001):
        if k == 1:
            r = 1.5
            terms.append(math.pi * r * r / 4 - r * r * math.asin(1 / r)
                         - math.sqrt(r * r - 1) + 1)
        else:
            rp, rm = k + 0.5, k - 0.5
            g = lambda r: r * r * math.asin(1 / r)
            terms.append(math.pi / 2 - (g(rp) - g(rm)) / k
                         - 2 / (math.sqrt(rp * rp - 1) + math.sqrt(rm * rm - 1)))
    return f"{math.fsum(terms):.5f}"

if __name__ == "__main__":
    print(solve())
