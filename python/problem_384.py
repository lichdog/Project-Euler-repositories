"""Problem 384: Sum of g(F(t), F(t-1)) for t=2..45 in the Rudin-Shapiro summatory sequence.
https://projecteuler.net/problem=384
Approach: Write S(m) for the sum of the first m Rudin-Shapiro terms, so
occurrences of a value in s(n) are occurrences in S(m) shifted by one.
Counting occurrences of a value in a dyadic block [0,2^p) satisfies a
recurrence obtained by splitting the block in half; memoised, it is fast.
The c-th occurrence is then located by walking down dyadic blocks, using
the block counts to decide which half contains it.
"""
from functools import lru_cache
import sys

sys.setrecursionlimit(10000)


def _s_pow(p):
    """S(2^p), the sum of b(i) for i < 2^p."""
    if p == 0:
        return 1
    return 1 << ((p + 1) // 2)


@lru_cache(maxsize=None)
def _block_count(p, t):
    """Number of m in [0, 2^p) with S(m) = t."""
    if t < 0:
        return 0
    if p == 0:
        return 1 if t == 0 else 0
    if p == 1:
        return 1 if t in (0, 1) else 0
    if t > (1 << (p // 2 + 1)):
        return 0
    a = _s_pow(p - 1)
    b = _s_pow(p - 2)
    tp = a + 2 * b - t
    return (
        _block_count(p - 1, t)
        + _block_count(p - 1, tp)
        + _block_count(p - 2, t - a)
        - _block_count(p - 2, tp)
    )


def _s_value(n):
    """S(n) = sum_{i<n} b(i), computed by dyadic splitting."""
    if n <= 1:
        return n
    p = n.bit_length() - 1
    big = 1 << p
    r = n - big
    if r <= big // 2:
        return _s_pow(p) + _s_value(r)
    return _s_pow(p) + 2 * _s_value(big // 2) - _s_value(r)


def _g(t, c):
    """Index n where s(n) = t for the c-th time (c >= 1, t >= 1)."""
    p = 62
    base = 0
    offset = 0  # S(base)
    eps = 1  # (-1)^{a(base)}
    while p > 0:
        # Lower half: S(base + r) = offset + eps * S(r) for r < 2^{p-1}.
        cnt = _block_count(p - 1, eps * (t - offset))
        if c <= cnt:
            p -= 1
        else:
            c -= cnt
            base += 1 << (p - 1)
            p -= 1
            offset = _s_value(base)
            eps = -1 if bin(base & (base >> 1)).count("1") % 2 else 1
    return base - 1


def solve():
    fib = [1, 1]
    while len(fib) <= 45:
        fib.append(fib[-1] + fib[-2])
    return sum(_g(fib[t], fib[t - 1]) for t in range(2, 46))


if __name__ == "__main__":
    print(solve())
