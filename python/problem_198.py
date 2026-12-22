"""Problem 198: Count ambiguous numbers between 0 and 1/100 whose reduced denominator is at most 10^8.
Approach: Ambiguous numbers are exactly midpoints of Farey neighbours a/b < c/d, with reduced denominator 2bd. Count neighbour pairs with bd <= 5*10^7 and midpoint below 1/100 by splitting on the size of b: enumerate (a,b) for small b and (c,d) for large b, counting the third denominator in its residue class.
Answer: 52374425
"""
from math import gcd, isqrt

def solve():
    limit = 50_000_000
    split = isqrt(limit)
    total = limit - 50  # left neighbour 0/1, right neighbour 1/d with d > 50
    for b in range(2, split + 1):
        d_max = limit // b
        for a in range(1, (b - 1) // 100 + 1):
            if gcd(a, b) != 1:
                continue
            d0 = (-pow(a, -1, b)) % b or b
            d_min = 50 // (b - 100 * a) + 1
            lo = d0
            if lo < d_min:
                lo += (d_min - lo + b - 1) // b * b
            if lo <= d_max:
                total += (d_max - lo) // b + 1
    for d in range(1, split + 1):
        b_max = limit // d
        if b_max <= split:
            continue
        for c in range(1, (d - 1) // 50 + 1):
            if gcd(c, d) != 1:
                continue
            b0 = 1 if d == 1 else (pow(c, -1, d) or d)
            first = split + 1 + (b0 - split - 1) % d
            hi = b_max
            if d < 100 * c:
                hi = min(hi, 49 // (100 * c - d))
            if first <= hi:
                total += (hi - first) // d + 1
    return total
if __name__ == "__main__":
    print(solve())
