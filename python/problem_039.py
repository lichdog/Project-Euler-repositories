"""Problem 39: Find the perimeter up to 1000 with the most integer right-triangle solutions.
Approach: Enumerate legs a <= b, derive the hypotenuse, and tally perimeters of exact triples.
Answer: 840
"""
from math import isqrt

def solve():
    counts = [0] * 1001
    for a in range(1, 500):
        for b in range(a, 500):
            c2 = a * a + b * b
            c = isqrt(c2)
            if c * c == c2 and a + b + c <= 1000:
                counts[a + b + c] += 1
    return max(range(1001), key=lambda p: counts[p])

if __name__ == "__main__":
    print(solve())
