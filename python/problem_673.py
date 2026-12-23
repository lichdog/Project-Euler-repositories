"""Problem 673: Beds and desks permutations for 500 students.
https://projecteuler.net/problem=673
Approach: A permutation preserves both pairings exactly when it commutes
with the bed and desk involutions.  The two involutions generate disjoint
alternating paths and cycles.  Components of the same type (path length
and endpoint single types, or cycle length) may be permuted, and each
component contributes its internal symmetries: a flip for even paths with
matching endpoint types, 2k symmetries for a cycle of length 2k, and only
the identity otherwise.  The count is the product over types.
"""
import math
import os
from collections import Counter

MOD = 999_999_937


def _read_pairs(path, n):
    partner = list(range(n))
    with open(path) as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            a, b = (int(x) - 1 for x in line.split(","))
            partner[a] = b
            partner[b] = a
    return partner


def count_permutations(bed, desk):
    n = len(bed)
    seen = [False] * n
    types = Counter()
    for start in range(n):
        if seen[start]:
            continue
        # Walk the component in both directions from start.
        component = []
        stack = [start]
        seen[start] = True
        while stack:
            v = stack.pop()
            component.append(v)
            for partner in (bed, desk):
                w = partner[v]
                if not seen[w]:
                    seen[w] = True
                    stack.append(w)
        length = len(component)
        bed_singles = [v for v in component if bed[v] == v]
        desk_singles = [v for v in component if desk[v] == v]
        if length == 1:
            types[("single",)] += 1
        elif not bed_singles and not desk_singles:
            types[("cycle", length // 2)] += 1
        elif length % 2 == 0:
            # Both endpoints have the same single type.
            kind = "bed" if bed_singles else "desk"
            types[("even-path", length, kind)] += 1
        else:
            types[("odd-path", length)] += 1
    total = 1
    for kind, count in types.items():
        if kind[0] == "cycle":
            internal = 2 * kind[1]
        elif kind[0] == "even-path":
            internal = 2
        else:
            internal = 1
        total = total * math.factorial(count) % MOD
        total = total * pow(internal, count, MOD) % MOD
    return total


def solve():
    here = os.path.dirname(os.path.abspath(__file__))
    bed = _read_pairs(os.path.join(here, "data", "0673_beds.txt"), 500)
    desk = _read_pairs(os.path.join(here, "data", "0673_desks.txt"), 500)
    return count_permutations(bed, desk)


if __name__ == "__main__":
    print(solve())
