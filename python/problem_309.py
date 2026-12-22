"""Problem 309: Count integer crossing-ladder configurations with ladder lengths below 10^6. https://projecteuler.net/problem=309
Approach: The wall heights must be integers, so each ladder forms a Pythagorean triple with the street width as one leg.  Enumerate all triples with hypotenuse below 10^6 by Euclid's formula, group them by width, and count pairs whose heights a, b satisfy (a+b) dividing ab, which is exactly the crossing height being integral.
Answer: 210139
"""
from collections import defaultdict
from math import gcd

def solve(limit=1000000):
    by_width = defaultdict(list)
    m = 2
    while m * m + 1 < limit:
        for n in range(1, m):
            if (m - n) % 2 == 0 or gcd(m, n) != 1:
                continue
            a = m * m - n * n
            b = 2 * m * n
            c = m * m + n * n
            if c >= limit:
                continue
            k = 1
            while k * c < limit:
                # Width can be either leg; the other leg is the height.
                by_width[k * a].append((k * c, k * b))
                by_width[k * b].append((k * c, k * a))
                k += 1
        m += 1
    count = 0
    for triples in by_width.values():
        if len(triples) < 2:
            continue
        triples.sort()
        heights = [h for _, h in triples]
        for i in range(len(heights)):
            a = heights[i]
            for j in range(i + 1, len(heights)):
                b = heights[j]
                if triples[i][0] == triples[j][0]:
                    continue
                if (a * b) % (a + b) == 0:
                    count += 1
    return count

if __name__ == "__main__":
    print(solve())
