"""Problem 955: Index of the 70th triangle number in a recurrence sequence.
Approach: Between triangle numbers the differences increase by 1 each step, so from a
triangle number T_m the sequence runs through T_m + T_k (k = 1, 2, ...). The next
triangle T_M satisfies M(M+1) - m(m+1) = k(k+1); writing u'v' = m(m+1) with
u' < v' gives k = (v' - u' - 1)/2 and M = (u' + v' - 1)/2, so the next triangle comes
from the largest divisor u' < m of m(m+1) with v' - u' odd and at least 3. Factorising
m and m+1 (Pollard rho) and enumerating divisors iterates the 70 phases.
Answer: 6795261671274
Link: https://projecteuler.net/problem=955
"""
import math
import random
from collections import Counter


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    # Deterministic for n < 3.3e24.
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard(n, rng):
    if n % 2 == 0:
        return 2
    while True:
        x = rng.randrange(n)
        c = rng.randrange(1, n)
        y = x
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def _factor(n, rng, out):
    if n == 1:
        return
    if _is_prime(n):
        out[n] += 1
        return
    d = _pollard(n, rng)
    _factor(d, rng, out)
    _factor(n // d, rng, out)


def _next_triangle(m, rng):
    """Given T_m in the sequence, return (M, k): next triangle T_M, k steps later."""
    fac = Counter()
    _factor(m, rng, fac)
    _factor(m + 1, rng, fac)
    divisors = [1]
    for p, e in fac.items():
        divisors = [d * p**i for d in divisors for i in range(e + 1)]
    N = m * (m + 1)
    best = None
    for u in divisors:
        if u < m and (best is None or u > best):
            v = N // u
            if (v - u) % 2 == 1 and v - u >= 3:
                best = u
    u = best
    v = N // u
    return (u + v - 1) // 2, (v - u - 1) // 2


def solve():
    rng = random.Random(955)
    m = 2  # a_0 = 3 = T_2, the 1st triangle number
    index = 0
    for count in range(2, 71):
        m, k = _next_triangle(m, rng)
        index += k
        if count == 10:
            assert index == 2964 and m * (m + 1) // 2 == 1439056
    return index


if __name__ == "__main__":
    print(solve())
