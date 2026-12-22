"""Problem 257: Count integer triangles whose area ratio for a corner triangle is integral.
Approach: With sides a<=b<=c the ratio is (a+b)(a+c)/(bc), so it is 2, 3 or 4.
The equilateral case gives ratio 4; the other two Diophantine equations are
parametrised by coprime pairs and summed with floor divisions.
Answer: 139012411
"""
import numpy as np


def solve():
    limit = 100_000_000
    total = limit // 3
    p = 1
    while 6 * p * p < limit:
        q = np.arange(p + 1, 2 * p, dtype=np.int64)
        q = q[(np.gcd(p, q) == 1) & (q % 2 == 1)]
        total += int(np.sum(limit // ((p + q) * (q + 2 * p))))
        p += 1
    p = 1
    while 4 * p * p < limit:
        q = np.arange(p + 1, 3 * p, dtype=np.int64)
        q = q[(np.gcd(p, q) == 1) & (q % 3 != 0)]
        denom = (p + q) * (q + 3 * p)
        if p % 2 == 1:
            denom = np.where(q % 2 == 1, denom // 2, denom)
        total += int(np.sum(limit // denom))
        p += 1
    return total


if __name__ == "__main__":
    print(solve())
