"""Problem 338: Counting rectangular grid-paper cuttings obtainable by one guillotine-style rearrangement.
https://projecteuler.net/problem=338
Approach: Obtainable rectangles are characterised by a ratio of consecutive integers; counting ordered representations and subtracting originals and double representations reduces the count to divisor summatory functions evaluated with a sieve and grouping.
"""
import math
import numpy as np

_J = np.arange(1, 1_000_001, dtype=np.int64)
_BUF = np.empty(1_000_000, dtype=np.int64)


def divisor_summatory(n):
    root = math.isqrt(n)
    np.floor_divide(n, _J[:root], out=_BUF[:root])
    return int(2 * np.sum(_BUF[:root]) - root * root)


def ordered_representations(n):
    root = math.isqrt(n)
    total = 0
    for m in range(1, root + 1):
        s = n // m
        a, r = divmod(s, m + 1)
        total += s * (s + 1) // 2 - ((m + 1) * a * (a + 1) // 2 + r * (a + 1))
        s = n // (m + 1)
        a, r = divmod(s, m)
        total += s * (s + 1) // 2 + (m * a * (a - 1) // 2 + a * (r + 1))
    m = root + 1
    while m <= n:
        s = n // m
        if s < 2:
            break
        m_max = n // s
        total += (m_max - m + 1) * (s * (s - 1) // 2)
        m = m_max + 1
    t = root + 2
    while t <= n:
        s = n // t
        if s < 1:
            break
        t_max = n // s
        total += (t_max - t + 1) * (s * (s + 1) // 2)
        t = t_max + 1
    return total


def adjacent_sum(n):
    a = np.arange(1, math.isqrt(n) + 1, dtype=np.int64)
    return int(np.sum(n // (a * (a + 1))))


def double_count(n):
    """Return sum_{a,b>=1} floor(n/(a*b))."""
    bound = min(n, 10_000_000)
    tau = np.zeros(bound + 1, dtype=np.int64)
    for d in range(1, math.isqrt(bound) + 1):
        tau[d * d::d] += 2
        tau[d * d] -= 1
    tau_prefix = np.cumsum(tau)
    del tau
    total = 0
    i_max = n // (bound + 1)
    for i in range(1, i_max + 1):
        total += divisor_summatory(n // i)
    i = i_max + 1
    while i <= n:
        q = n // i
        i_next = n // q if q else n
        total += (i_next - i + 1) * int(tau_prefix[q])
        i = i_next + 1
    return total


def G(n):
    return (
        ordered_representations(n)
        + divisor_summatory(n)
        - double_count(n)
        - adjacent_sum(n)
    )


def solve():
    return G(10**12) % 10**8


if __name__ == "__main__":
    print(solve())
