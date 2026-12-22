"""Problem 142: Find the smallest x+y+z with x>y>z>0 and all pairwise sums and differences perfect squares.
Approach: Pairs a>b of equal parity give x=(a^2+b^2)/2 and a candidate for y or z; group candidates by x and test pairs, doubling the search bound until one is found.
Answer: 1006193
"""
from math import isqrt
def search(bound):
    best = None
    seen = {}
    a = 2
    while a * a < bound:
        for b in range(1, a):
            if (a - b) % 2:
                continue
            x = (a * a + b * b) // 2
            value = (a * a - b * b) // 2
            previous = seen.get(x)
            if previous is None:
                seen[x] = value
                continue
            candidates = previous if isinstance(previous, list) else [previous]
            for other in candidates:
                y, z = (value, other) if value > other else (other, value)
                if y == z:
                    continue
                sum_root = isqrt(y + z)
                diff_root = isqrt(y - z)
                if sum_root * sum_root == y + z and diff_root * diff_root == y - z:
                    total = x + y + z
                    if best is None or total < best:
                        best = total
            candidates.append(value)
            seen[x] = candidates
        a += 1
    return best
def solve():
    bound = 250000
    while True:
        result = search(bound)
        if result is not None and result <= bound:
            return result
        bound *= 2
if __name__ == "__main__":
    print(solve())
