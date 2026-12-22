"""Problem 155: Count distinct capacitances obtainable from up to 18 identical capacitors in series/parallel circuits.
Approach: Store only capacitances at most 1 (reciprocals supply the rest), encoded as small reduced pairs, and combine exact-size partitions in all orientations.
Answer: 3857447
"""
from math import gcd
def solve():
    shift = 13
    mask = (1 << shift) - 1
    sets = [None, {(1 << shift) | 1}]
    all_values = {(1 << shift) | 1}
    for k in range(2, 19):
        current = set()
        add = current.add
        for i in range(1, k // 2 + 1):
            if i == 1:
                for value in sets[k - 1]:
                    p, q = value >> shift, value & mask
                    add((p << shift) | (p + q))
                    add((q << shift) | (p + q))
                continue
            left = [(v >> shift, v & mask) for v in sets[i]]
            right = [(v >> shift, v & mask) for v in sets[k - i]]
            for p1, q1 in left:
                for p2, q2 in right:
                    x, y = p1 * q2, p2 * q1
                    u, v = p1 * p2, q1 * q2
                    total = x + y
                    if total <= v:
                        g = gcd(total, v)
                        add(((total // g) << shift) | (v // g))
                    else:
                        g = gcd(v, total)
                        add(((v // g) << shift) | (total // g))
                    g = gcd(u, total)
                    add(((u // g) << shift) | (total // g))
                    denom = u + v
                    g = gcd(y, denom)
                    add(((y // g) << shift) | (denom // g))
                    g = gcd(x, denom)
                    add(((x // g) << shift) | (denom // g))
        sets.append(current)
        all_values |= current
    return 2 * len(all_values) - 1
if __name__ == "__main__":
    print(solve())
