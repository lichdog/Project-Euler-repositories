"""Problem 86: Find the smallest cuboid size limit giving over a million integer shortest routes.
Approach: For each longest side, count pairs for the other sides whose sum makes a Pythagorean hypotenuse.
Answer: 1818
"""
from math import isqrt
def solve():
    total = 0
    m = 1
    while True:
        for s in range(2, 2 * m + 1):
            hyp = isqrt(m * m + s * s)
            if hyp * hyp == m * m + s * s:
                high = min(m, s - 1)
                y_min = max(max(1, s - m), (s + 1) // 2)
                if high >= y_min:
                    total += high - y_min + 1
        if total > 1_000_000:
            return m
        m += 1
if __name__ == "__main__":
    print(solve())
