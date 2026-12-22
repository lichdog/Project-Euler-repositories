"""Problem 406: Optimal worst-case cost of a guessing game with asymmetric costs.
https://projecteuler.net/problem=406
Approach: With budget T the largest searchable set size is the number of
guess sequences with p right moves and q left moves, p*a+q*b <= T, counted
with multiplicity binomial(p+q,p).  Hence C(n,a,b) is the value p*a+q*b at
which the cumulative count, sorted by that value, first reaches n.  Here
a^2 and b^2 are integers, so candidate values are compared exactly.
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb, isqrt

getcontext().prec = 50

def _count_leq(n_cap, a2, b2, t_float):
    """Number of sequences with p*sqrt(a2)+q*sqrt(b2) <= t_float, capped."""
    total = 0
    p = 0
    while p * (a2 ** 0.5) <= t_float:
        # Largest q with q*sqrt(b2) <= t_float - p*sqrt(a2).
        rem = t_float - p * (a2 ** 0.5)
        q_max = int(rem / (b2 ** 0.5))
        while (q_max + 1) * (b2 ** 0.5) <= rem:
            q_max += 1
        while q_max >= 0 and q_max * (b2 ** 0.5) > rem:
            q_max -= 1
        for q in range(q_max + 1):
            total += comb(p + q, p)
            if total >= n_cap:
                return total
        p += 1
    return total

def _compare(p1, q1, p2, q2, a2, b2):
    """Sign of (p1-p2)*sqrt(a2) + (q1-q2)*sqrt(b2), exactly."""
    A = p1 - p2
    B = q1 - q2
    if A == 0 and B == 0:
        return 0
    if A >= 0 and B >= 0:
        return 1
    if A <= 0 and B <= 0:
        return -1
    # Opposite signs: compare A^2*a2 with B^2*b2.
    left = A * A * a2
    right = B * B * b2
    if left == right:
        return 0
    if A > 0:  # A*sqrt(a2) vs |B|*sqrt(b2)
        return 1 if left > right else -1
    else:
        return 1 if right > left else -1

def C(n, a2, b2):
    """C(n, sqrt(a2), sqrt(b2)) as a Decimal."""
    if n <= 1:
        return Decimal(0)
    # Binary search a budget whose sequence count reaches n.
    lo, hi = 0.0, 1.0
    while _count_leq(n, a2, b2, hi) < n:
        hi *= 2
    for _ in range(80):
        mid = (lo + hi) / 2
        if _count_leq(n, a2, b2, mid) >= n:
            hi = mid
        else:
            lo = mid
    # Collect candidate pairs (p,q) with value near hi; the exact threshold
    # is one of them.  Generate all pairs with value <= hi + max(a,b).
    a = a2 ** 0.5
    b = b2 ** 0.5
    limit = hi + max(a, b)
    candidates = []
    p = 0
    while p * a <= limit:
        q_max = int((limit - p * a) / b) + 1
        for q in range(q_max + 1):
            if p * a + q * b <= limit:
                candidates.append((p, q))
        p += 1
    # Sort candidates by exact value using a float key first, then verify
    # neighbouring order exactly and fix any inversions by insertion sort
    # on the (small) window around the crossing point.  Simpler and safe:
    # sort with an exact comparator via functools.cmp_to_key; candidate
    # counts here are at most a few tens of thousands.
    from functools import cmp_to_key
    candidates.sort(key=cmp_to_key(
        lambda x, y: _compare(x[0], x[1], y[0], y[1], a2, b2)))
    total = 0
    i = 0
    while i < len(candidates):
        j = i
        # Group equal values (possible when a2/b2 is a rational square).
        while (j < len(candidates) and
               _compare(candidates[j][0], candidates[j][1],
                        candidates[i][0], candidates[i][1], a2, b2) == 0):
            total += comb(candidates[j][0] + candidates[j][1], candidates[j][0])
            j += 1
        if total >= n:
            p, q = candidates[i]
            return p * Decimal(a2).sqrt() + q * Decimal(b2).sqrt()
        i = j
    raise AssertionError("candidate generation failed")

def solve():
    fib = [0, 1]
    for _ in range(35):
        fib.append(fib[-1] + fib[-2])
    # F_1 = F_2 = 1 in the statement; fib[k] here is the standard Fib(k).
    total = Decimal(0)
    for k in range(1, 31):
        total += C(10 ** 12, k, fib[k])
    return total

if __name__ == "__main__":
    print(f"{solve():.8f}")
