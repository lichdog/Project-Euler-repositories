"""Problem 466: Number of distinct entries in a 64 by 10^16 multiplication table.
https://projecteuler.net/problem=466
Approach: Group distinct products by their least factor m from the short side.  For fixed m, the second factor must avoid divisibility by every i/gcd(i,m) with i>m; keeping only the minimal such divisors and applying inclusion-exclusion over their subsets (pruning when the least common multiple exceeds the table width) counts the admissible second factors.
Answer: {ans}
"""
import math
import numpy as np

def _count_avoiding(divisors, limit):
    lcms = np.array([1], dtype=np.int64)
    signs = np.array([1], dtype=np.int64)
    for d in divisors:
        new_lcms = lcms // np.gcd(lcms, d) * d
        keep = new_lcms <= limit
        lcms = np.concatenate([lcms, new_lcms[keep]])
        signs = np.concatenate([signs, -signs[keep]])
    return int(np.sum(signs * (limit // lcms)))

def solve(m=64, n=10 ** 16):
    total = 0
    for least in range(1, m + 1):
        values = {i // math.gcd(i, least) for i in range(least + 1, m + 1)}
        minimal = [v for v in values
                   if not any(v != u and v % u == 0 for u in values)]
        total += _count_avoiding(sorted(minimal), n)
    return total

if __name__ == "__main__":
    print(solve())
