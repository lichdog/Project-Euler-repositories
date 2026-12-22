"""Problem 295: Count lenticular radius pairs with both radii at most 100000.
Approach: A hole's chord joins lattice points differing by odd coprime (a, b); with q=(a^2+b^2)/2 the possible squared radii are q(2j^2+2j+1) for j past a threshold where the cap across the chord contains no lattice point.  Each q gives a family of radii, and distinct pairs are counted by inclusion-exclusion over family overlaps.
Answer: 4884650818
"""
from collections import Counter
from math import gcd, isqrt
import numpy as np

def _threshold(a, b):
    # Smallest j for which the cap across chord (a, b) is lattice-free.
    # A lattice point at signed distance parameter t >= 1 from the chord
    # line, with projection offset A, lies in the cap exactly when
    # A^2 < q^2 - 2q(2j+1)t - t^2; A is fixed modulo 2q by t.
    q = (a * a + b * b) // 2
    if q <= 1:
        return 0
    t = np.arange(1, q, dtype=np.int64)
    d = (-b * t * pow(a, -1, 2 * q)) % (2 * q)
    offset = d - q
    num = q * q - t * t - offset * offset
    jmax = np.where(num > 2 * q * t, (num - 2 * q * t - 1) // (4 * q * t), -1)
    return int(jmax.max()) + 1

def _threshold_lower(a, b):
    # The t = 1 case of the threshold computation, as a cheap filter.
    q = (a * a + b * b) // 2
    if q <= 1:
        return 0
    offset = (-b * pow(a, -1, 2 * q)) % (2 * q) - q
    num = q * q - 1 - offset * offset
    if num <= 2 * q:
        return 0
    return (num - 2 * q - 1) // (4 * q) + 1

def solve():
    n = 100000
    # The threshold is at least (b-1)/2 for b = max(a, b), which forces
    # b^2 + 1 <= 2n for any family containing a radius at most n.
    families = {}
    for a in range(1, isqrt(2 * n - 1) + 1, 2):
        for b in range(a, isqrt(2 * n - 1) + 1, 2):
            if gcd(a, b) != 1:
                continue
            q = (a * a + b * b) // 2
            jl = _threshold_lower(a, b)
            if q * (2 * jl * jl + 2 * jl + 1) > n * n:
                continue
            j0 = _threshold(a, b)
            if q * (2 * j0 * j0 + 2 * j0 + 1) > n * n:
                continue
            if q not in families or j0 < families[q]:
                families[q] = j0
    sizes = []
    first_seen = {}
    overlaps = {}
    for qi, (q, j0) in enumerate(sorted(families.items())):
        size = 0
        j = j0
        while q * (2 * j * j + 2 * j + 1) <= n * n:
            r2 = q * (2 * j * j + 2 * j + 1)
            size += 1
            j += 1
            if r2 in overlaps:
                overlaps[r2].append(qi)
            elif r2 in first_seen:
                overlaps[r2] = [first_seen.pop(r2), qi]
            else:
                first_seen[r2] = qi
        sizes.append(size)
    ans = sum(size * (size + 1) // 2 for size in sizes)
    subset_counts = Counter()
    for fams in overlaps.values():
        for mask in range(1, 1 << len(fams)):
            if mask & (mask - 1) == 0:
                continue  # singletons already counted via sizes
            subset = tuple(fams[i] for i in range(len(fams)) if mask >> i & 1)
            subset_counts[subset] += 1
    for subset, c in subset_counts.items():
        term = c * (c + 1) // 2
        ans += term if len(subset) % 2 == 1 else -term
    return ans

if __name__ == "__main__":
    print(solve())
