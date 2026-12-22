"""Problem 322: Count binomial coefficients C(i,n), n <= i < 10^18 with n = 10^12-10, divisible by 10. https://projecteuler.net/problem=322
Approach: By Lucas' theorem, C(i,n) is not divisible by 10 exactly when it is odd (n is a submask of i) or not divisible by 5 (each base-5 digit of i is at least that of n).  The first two counts are digit DPs; for the intersection, writing i = n+t makes both conditions carry-free additions, so t has bounded base-5 digits and t & n = 0, which is counted by splitting t at 5^18 and checking the high part with NumPy over worker processes.
Answer: 999998760323313995
"""
import os
from multiprocessing import Pool
import numpy as np

_N = 10 ** 12 - 10
_M = 10 ** 18
_Y = None

def _count_odd(m, n):
    dp = {1: 1}
    for bit in range(60, -1, -1):
        ndp = {}
        x_bit = m >> bit & 1
        n_bit = n >> bit & 1
        for tight, count in dp.items():
            for i_bit in (0, 1):
                if n_bit and not i_bit:
                    continue
                if tight and i_bit > x_bit:
                    continue
                key = tight and i_bit == x_bit
                ndp[key] = ndp.get(key, 0) + count
        dp = ndp
    return sum(dp.values())

def _count_not_div5(m, n):
    def digits(x):
        out = []
        while x:
            out.append(x % 5)
            x //= 5
        return out[::-1]

    m_digits = digits(m)
    n_digits = digits(n)
    n_digits = [0] * (len(m_digits) - len(n_digits)) + n_digits
    dp = {1: 1}
    for m_digit, n_digit in zip(m_digits, n_digits):
        ndp = {}
        for tight, count in dp.items():
            for i_digit in range(n_digit, 5):
                if tight and i_digit > m_digit:
                    continue
                key = tight and i_digit == m_digit
                ndp[key] = ndp.get(key, 0) + count
        dp = ndp
    return sum(dp.values())

def _intersection_chunk(lows):
    y = _Y
    limit = _M - _N
    buf = np.empty(len(y), dtype=np.int64)
    total = 0
    for x in lows:
        hi = int(np.searchsorted(y, limit - x, side="left"))
        np.add(y[:hi], x, out=buf[:hi])
        np.bitwise_and(buf[:hi], _N, out=buf[:hi])
        total += hi - int(np.count_nonzero(buf[:hi]))
    return total

def _count_intersection(m, n):
    global _Y, _M, _N
    _M, _N = m, n
    n_digits = []
    x = n
    while x:
        n_digits.append(x % 5)
        x //= 5
    k = len(n_digits)
    lows = [0]
    for pos, digit in enumerate(n_digits):
        lows = [v + d * 5 ** pos for v in lows for d in range(5 - digit)]
    step = 5 ** k
    _Y = np.arange((m - n - 1) // step + 1, dtype=np.int64) * step
    workers = min(4, os.cpu_count() or 1)
    if workers == 1 or len(lows) < 100:
        return _intersection_chunk(lows)
    chunks = [lows[i::workers * 4] for i in range(workers * 4)]
    with Pool(workers) as pool:
        return sum(pool.map(_intersection_chunk, chunks))

def solve(m=10 ** 18, n=10 ** 12 - 10):
    not_divisible = (
        _count_odd(m, n)
        + _count_not_div5(m, n)
        - _count_intersection(m, n)
    )
    return (m - n) - not_divisible

if __name__ == "__main__":
    print(solve())
