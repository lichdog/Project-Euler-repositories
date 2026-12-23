"""Worst-case questions to find a magic bean on three plates.

https://projecteuler.net/problem=847

A triple (a,b,c) can be resolved in k questions iff the powers
1, 2, 4, ..., 2^(k-1) can be distributed among the three plates so that the
assigned capacities cover all but at most one bean: the first question
splits off a subset of one plate, and induction on k gives exactly this
capacity picture (checked against the exact game recursion for small
triples).  Let F_k(N) count ordered triples with sum <= N resolvable in k
questions.  With P = 2^(k-1), either some plate exceeds P, in which case it
must receive the largest power and the reduced triple is counted by
F_{k-1}, or every plate is at most P, in which case resolvability is that
the two smallest plates sum to at most P.  The latter count is evaluated by
inclusion-exclusion over the three pair-sum events, each piece being a
quadratic polynomial sum.  Finally H(N) = sum_{k>=1} (total - F_{k-1}(N)).

Answer: 381868244
"""
from fractions import Fraction
from functools import lru_cache

MOD = 1_000_000_007


def sum_quad(c0, c1, c2, lo, hi):
    """Sum_{t=lo}^{hi} c0 + c1 t + c2 t^2 (exact)."""
    if hi < lo:
        return 0
    c0, c1, c2 = Fraction(c0), Fraction(c1), Fraction(c2)

    def prefix(n):
        if n < 0:
            return Fraction(0)
        return (c0 * (n + 1) + c1 * n * (n + 1) / 2
                + c2 * n * (n + 1) * (2 * n + 1) / 6)

    val = prefix(hi) - prefix(lo - 1)
    assert val.denominator == 1
    return int(val)


def count_e(p, n):
    """|b+c <= p| within 0<=a,b,c<=p, a+b+c<=n."""
    s_max = min(p, n)
    # s <= n-p: a has p+1 choices; else n-s+1 choices.
    split = min(s_max, n - p)
    total = 0
    if split >= 0:
        total += sum_quad(p + 1, p + 1, 0, 0, split)
    lo = max(0, split + 1)
    # (s+1)(n-s+1) = (n+1) + n s - s^2
    total += sum_quad(n + 1, n, -1, lo, s_max)
    return total


def count_e2(p, n):
    """|b+c <= p and a+c <= p| within the same domain."""
    if n <= p:
        # sum_{t=0}^n (n-t+1)(n-t+2)/2, t = c
        # = sum_{u=0}^n (u+1)(u+2)/2 with u = n-t
        return sum_quad(1, Fraction(3, 2), Fraction(1, 2), 0, n)
    total = 0
    threshold = 2 * p - n  # t >= threshold: a,b unconstrained beyond p-t
    hi1 = min(p, threshold - 1)
    if hi1 >= 0:
        # (p-t+1)^2 - (2p-n-t)(2p-n-t+1)/2
        # expand in t
        a = p + 1
        b = 2 * p - n
        # (a-t)^2 - ((b-t)^2 + (b-t))/2
        c0 = a * a - Fraction(b * b + b, 2)
        c1 = -2 * a + Fraction(2 * b + 1, 2)
        c2 = Fraction(1, 2)
        total += sum_quad(c0, c1, c2, 0, hi1)
    lo2 = max(0, threshold)
    # (p-t+1)^2
    total += sum_quad((p + 1) ** 2, -2 * (p + 1), 1, lo2, p)
    return total


def count_e3(p, n):
    """All three pair sums <= p, total sum <= n."""
    s_max = min(n, 3 * p // 2)
    total = 0
    hi1 = min(s_max, p)
    # C(s+2,2)
    total += sum_quad(1, Fraction(3, 2), Fraction(1, 2), 0, hi1)
    lo2 = max(p + 1, 0)
    if lo2 <= s_max:
        # C(3p-2s+2, 2) = ((3p+2-2s)(3p+1-2s))/2
        a = 3 * p + 2
        b = 3 * p + 1
        total += sum_quad(Fraction(a * b, 2), -(a + b), 2, lo2, s_max)
    return total


def count_g(p, n):
    return 3 * count_e(p, n) - 3 * count_e2(p, n) + count_e3(p, n)


@lru_cache(maxsize=None)
def f_value(k, n):
    if k == 0:
        return 4 if n >= 1 else 1
    p = 2 ** (k - 1)
    total = count_g(p, n)
    if n > p:
        m = min(p, n - p)
        pairs = (m + 1) * (m + 2) // 2
        total += 3 * (f_value(k - 1, m) - pairs)
    return total


def h_value(n):
    total_triples = (n + 3) * (n + 2) * (n + 1) // 6
    total = 0
    k = 1
    while True:
        f_prev = f_value(k - 1, n)
        if f_prev >= total_triples:
            break
        total += total_triples - f_prev
        k += 1
    return total


def solve():
    assert h_value(6) == 203
    assert h_value(20) == 7718
    assert h_value(111) == 1634144
    ans = h_value(1111111111111111111) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
