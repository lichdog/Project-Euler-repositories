"""Problem 535: Last nine digits of the sum of the first 10^18 terms of the fractal sequence.
https://projecteuler.net/problem=535
Approach: The sequence is built in blocks: before the i-th non-circled term (itself the i-th term of the sequence) come floor(sqrt) new circled integers 1, 2, 3, ....  Hence, with m the number of non-circled terms among the first n and A(m) the sum of floor(sqrt) over the first m terms, m is determined by m + A(m) <= n, and both the term sum and A recurse from n to m ~ (3n/2)^(2/3).
"""
from functools import lru_cache
from itertools import accumulate
from math import isqrt

LIM = 600_000


def _build_base():
    seq = [0]  # 1-indexed
    next_circled = 1
    i = 1
    while len(seq) <= LIM:
        b = 1 if i == 1 else seq[i]
        r = isqrt(b)
        seq.extend(range(next_circled, next_circled + r))
        next_circled += r
        seq.append(b)
        i += 1
    del seq[LIM + 1 :]
    t_base = [0] + list(accumulate(seq[1:]))
    a_base = [0] + list(accumulate(isqrt(x) for x in seq[1:]))
    return t_base, a_base


T_BASE, A_BASE = _build_base()


def _floor_sqrt_sum(c):
    """Sum_{j=1}^c floor(sqrt(j))."""
    s = isqrt(c)
    if s == 0:
        return 0
    return (s - 1) * s * (2 * s - 1) // 3 + (s - 1) * s // 2 + s * (c - s * s + 1)


@lru_cache(maxsize=None)
def A(n):
    """Sum of floor(sqrt(term)) over the first n terms."""
    if n <= LIM:
        return A_BASE[n]
    m = count_noncircled(n)
    return _floor_sqrt_sum(n - m) + A(m)


@lru_cache(maxsize=None)
def T(n):
    """Sum of the first n terms."""
    if n <= LIM:
        return T_BASE[n]
    m = count_noncircled(n)
    c = n - m
    return c * (c + 1) // 2 + T(m)


def count_noncircled(n):
    """Largest m with m + A(m) <= n (non-circled terms among first n)."""
    if n <= LIM:
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid + A_BASE[mid] <= n:
                lo = mid
            else:
                hi = mid - 1
        return lo
    guess = int((1.5 * n) ** (2 / 3))
    m = guess + int((1.5 * guess) ** (2 / 3))
    for _ in range(200):
        total = m + A(m)
        if total <= n:
            if m + 1 + A(m + 1) > n:
                return m
            m += max(1, (n - total) // (isqrt(m) + 1))
        else:
            m -= max(1, (total - n) // (isqrt(m) + 1))
    raise RuntimeError("count_noncircled did not converge")


def solve():
    return f"{T(10**18) % 10**9:09d}"


if __name__ == "__main__":
    print(solve())
