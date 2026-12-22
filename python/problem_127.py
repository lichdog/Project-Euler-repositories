"""Problem 127: Sum c below 120000 over coprime a<b with a+b=c and rad(abc)<c.
Approach: Sieve radicals, then for each c only try a in increasing radical order while rad(a) can still satisfy the bound.
Answer: 18407904
"""
from math import gcd
def solve():
    limit = 120000
    rad = [1] * limit
    for p in range(2, limit):
        if rad[p] == 1:
            for multiple in range(p, limit, p):
                rad[multiple] *= p
    by_rad = sorted(range(1, limit), key=rad.__getitem__)
    total = 0
    for c in range(3, limit):
        rad_c = rad[c]
        # rad(b) >= 2, so rad(a) <= (c-1) // (2*rad_c) is necessary.
        max_rad_a = (c - 1) // (2 * rad_c)
        if max_rad_a < 1:
            continue
        half = c // 2
        for a in by_rad:
            rad_a = rad[a]
            if rad_a > max_rad_a:
                break
            if a >= half:
                continue
            if rad_a * rad[c - a] * rad_c < c and gcd(a, c) == 1:
                total += c
    return total
if __name__ == "__main__":
    print(solve())
