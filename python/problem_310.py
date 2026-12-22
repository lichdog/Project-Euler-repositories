"""Problem 310: Count losing positions (a,b,c) with a <= b <= c <= 100000 in Nim Square. https://projecteuler.net/problem=310
Approach: Grundy numbers for a single heap are computed by mex over square removals.  Ordered triples with xor zero are counted from Grundy frequencies, then converted to unordered triples by separating the cases of equal heap sizes.
Answer: 2586528661783
"""
import numpy as np
from collections import Counter

def solve(limit=100000):
    grundy = np.zeros(limit + 1, dtype=np.int64)
    squares = np.arange(1, int(limit ** 0.5) + 1) ** 2
    for n in range(1, limit + 1):
        present = np.zeros(128, dtype=bool)
        present[grundy[n - squares[squares <= n]]] = True
        grundy[n] = int(np.argmin(present))
    freq = Counter(int(g) for g in grundy)
    ordered = 0
    for u, fu in freq.items():
        for v, fv in freq.items():
            ordered += fu * fv * freq.get(u ^ v, 0)
    sizes = limit + 1
    f0 = freq[0]
    # All equal: f0.  Exactly two equal (unordered): f0 * (sizes - 1),
    # contributing three times that many ordered triples.  The rest are
    # all distinct and are counted six times in the ordered total.
    exactly_two = f0 * (sizes - 1)
    return f0 + exactly_two + (ordered - f0 - 3 * exactly_two) // 6

if __name__ == "__main__":
    print(solve())
