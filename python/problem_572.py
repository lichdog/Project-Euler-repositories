"""Problem 572: Count of idempotent 3x3 integer matrices with entries bounded by 200.
https://projecteuler.net/problem=572
Approach: Rank-one idempotents are u v^T with u.v=1, and rank-two idempotents are complements of such matrices; counting the vector pairs by their smaller sup-norm side, grouped by coordinate type, gives both counts.
"""
import math
from collections import Counter


def egcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x1, y1 = egcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def ceil_div(a, b):
    return -((-a) // b)


def count_box(u, intervals):
    """Number of v in the box `intervals` with u.v = 1."""
    order = sorted(range(3), key=lambda i: intervals[i][1] - intervals[i][0])
    u = [u[i] for i in order]
    intervals = [intervals[i] for i in order]
    p, q = u[1], u[2]
    ylo, yhi = intervals[1]
    zlo, zhi = intervals[2]
    total = 0
    if p == 0 and q == 0:
        for v0 in range(intervals[0][0], intervals[0][1] + 1):
            if u[0] * v0 == 1:
                total += (yhi - ylo + 1) * (zhi - zlo + 1)
        return total
    if p == 0 or q == 0:
        # One of the last two coordinates is forced by the equation.
        for v0 in range(intervals[0][0], intervals[0][1] + 1):
            rest = 1 - u[0] * v0
            if p == 0:
                if rest % q == 0 and zlo <= rest // q <= zhi:
                    total += yhi - ylo + 1
            else:
                if rest % p == 0 and ylo <= rest // p <= yhi:
                    total += zhi - zlo + 1
        return total
    g, yp, zp = egcd(p, q)
    dy, dz = q // g, -(p // g)
    for v0 in range(intervals[0][0], intervals[0][1] + 1):
        rest = 1 - u[0] * v0
        if rest % g:
            continue
        y0 = yp * (rest // g)
        z0 = zp * (rest // g)
        tlo, thi = -10**18, 10**18
        for coeff, base, lo, hi in (
            (dy, y0, ylo, yhi),
            (dz, z0, zlo, zhi),
        ):
            if coeff > 0:
                tlo = max(tlo, ceil_div(lo - base, coeff))
                thi = min(thi, (hi - base) // coeff)
            elif coeff < 0:
                tlo = max(tlo, math.ceil((hi - base) / coeff))
                thi = min(thi, math.floor((lo - base) / coeff))
            elif not lo <= base <= hi:
                tlo, thi = 1, 0
                break
        if thi >= tlo:
            total += thi - tlo + 1
    return total


def solve(n=200):
    threshold = math.isqrt(n + 1)
    small1 = both1 = small2 = both2 = 0
    # u is grouped by sorted absolute values; coordinate permutations
    # and sign flips of coordinates do not change any of the counts.
    for a in range(1, threshold + 1):
        for b in range(a + 1):
            for c in range(b + 1):
                u = (a, b, c)
                multiplicity = 6
                for count in Counter(u).values():
                    multiplicity //= math.factorial(count)
                multiplicity *= 2 ** sum(1 for x in u if x)
                # Rank one: |v_j| <= n/a for every j.
                bound = n // a
                small1 += multiplicity * count_box(u, [(-bound, bound)] * 3)
                both_bound = min(threshold, bound)
                both1 += multiplicity * count_box(
                    u, [(-both_bound, both_bound)] * 3
                )
                # Rank two: N = u v^T must satisfy |N_ij| <= n off the
                # diagonal and 1-n <= N_ii <= n+1 on it, giving an
                # interval for each coordinate of v.
                intervals = []
                feasible = True
                for j in range(3):
                    lo, hi = -10**9, 10**9
                    for i in range(3):
                        if i != j and u[i]:
                            limit = n // u[i]
                            lo = max(lo, -limit)
                            hi = min(hi, limit)
                    if u[j]:
                        lo = max(lo, ceil_div(1 - n, u[j]))
                        hi = min(hi, (n + 1) // u[j])
                    if lo > hi:
                        feasible = False
                        break
                    intervals.append((lo, hi))
                if feasible:
                    small2 += multiplicity * count_box(u, intervals)
                    both_intervals = [
                        (max(lo, -threshold), min(hi, threshold))
                        for lo, hi in intervals
                    ]
                    if all(lo <= hi for lo, hi in both_intervals):
                        both2 += multiplicity * count_box(u, both_intervals)
    # By symmetry between u and v, ordered pairs with both sup-norms
    # above the threshold cannot occur, since their product would
    # exceed n+1.  Dividing by two identifies (u, v) with (-u, -v).
    rank1 = (2 * small1 - both1) // 2
    rank2 = (2 * small2 - both2) // 2
    return 2 + rank1 + rank2  # zero matrix and identity


if __name__ == "__main__":
    print(solve())
