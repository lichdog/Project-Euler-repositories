"""Smallest integer with the same factor-tree shape as n!!, summed.

https://projecteuler.net/problem=829

The factor tree of a prime is a leaf; a composite m splits into the
closest factor pair a <= b (a the largest divisor of m not exceeding
sqrt(m)), recursively.  For each n we need the smallest m whose tree
shape equals that of n!!.

For a shape S and a bound B we list every m <= B with shape S, together
with the sorted divisors of m.  A leaf gives the primes up to B.  For
S = (L, R) we combine a from the list for L (a <= sqrt(B)) with b from
the list for R, subject to three necessary conditions that keep the
lists small, plus one exact test:

* b <= B / a;
* if R has k >= 3 leaves then b < a^(k/(k-2)): writing p for the
  smallest prime factor of b, the divisor a*p of a*b must exceed
  sqrt(a*b), so b < a*p^2, and p^k <= b gives b^(k-2) < a^k;
* if R is composite, the left child of b is a divisor of a*b not
  exceeding sqrt(b) <= sqrt(a*b), so it must not exceed a;
* exact test: no divisor of a*b lies in (a, sqrt(a*b)].  Every divisor
  of a*b is x*y with x | a and y | b, so this is checked against the
  stored divisor lists by binary search.

Starting from B = 2^(number of leaves) and doubling B until the list
for the shape of n!! is nonempty gives M(n) as its first entry, since
the list contains every candidate up to B.  Summing M(n) for
n = 2..31 (with M(9) = 72 as in the statement) gives the answer.

Answer: 41768797657018024 (unverified: final script OOM-killed on rerun 2026-12-23; value from prototype runs of same algorithm)
"""
import math
from array import array
from bisect import bisect_right
from functools import lru_cache


def factorize(m):
    factors = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            factors[d] = factors.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        factors[m] = factors.get(m, 0) + 1
    return factors


def shape_of(m):
    """Tree shape of m: None for a prime leaf, else (left, right)."""
    divisors = [1]
    for p, e in factorize(m).items():
        divisors = [d * p ** k for d in divisors for k in range(e + 1)]
    a = max(d for d in divisors if d <= math.isqrt(m))
    if a == 1:
        return None
    return (shape_of(a), shape_of(m // a))


@lru_cache(maxsize=None)
def leaves(shape):
    if shape is None:
        return 1
    return leaves(shape[0]) + leaves(shape[1])


def primes_upto(n):
    if n < 2:
        return ()
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((n - i * i) // i + 1)
    return tuple(i for i in range(2, n + 1) if sieve[i])


@lru_cache(maxsize=None)
def candidates(shape, bound, left_cap):
    """All (value, sorted divisors) with the given shape and value <= bound.

    Divisors are stored as array('Q'); for a prime leaf they are None,
    standing for (1, value).  left_cap, when nonzero, additionally
    requires the immediate left child of the value to be at most
    left_cap (used for right children).
    """
    if bound < 2:
        return ()
    if shape is None:
        return tuple((p, None) for p in primes_upto(bound))
    left, right = shape
    k_right = leaves(right)
    a_max = math.isqrt(bound)
    if left_cap:
        a_max = min(a_max, left_cap)
    found = {}
    left_candidates = (((p, None) for p in primes_upto(a_max))
                       if left is None else candidates(left, a_max, 0))
    for a, a_divisors in left_candidates:
        if a_divisors is None:
            a_divisors = (1, a)
        b_max = bound // a
        if k_right >= 3:
            # Largest b with b^(k_right - 2) < a^k_right.
            limit = int(round(a ** (k_right / (k_right - 2)))) + 2
            while limit ** (k_right - 2) >= a ** k_right:
                limit -= 1
            while (limit + 1) ** (k_right - 2) < a ** k_right:
                limit += 1
            b_max = min(b_max, limit)
        if b_max < a:
            continue
        right_candidates = (((p, None) for p in primes_upto(b_max))
                            if right is None
                            else candidates(right, b_max, a))
        for b, b_divisors in right_candidates:
            if b < a:
                continue
            m = a * b
            if m in found:
                continue
            root = math.isqrt(m)
            # Reject if some divisor x*y (x | a, y | b) lies in (a, root].
            # When b is prime and b >= a this never happens: a divisor
            # x*b with x | a and x*b <= sqrt(a*b) forces x = 1, giving
            # b itself, which exceeds sqrt(a*b) unless b = a.
            for y in b_divisors if right is not None else ():
                if y > root:
                    break
                i = bisect_right(a_divisors, a // y)
                if i < len(a_divisors) and a_divisors[i] <= root // y:
                    break
            else:
                if b_divisors is None:
                    b_divisors = (1, b)
                divisors = array("Q", sorted(
                    {x * y for x in a_divisors for y in b_divisors}))
                found[m] = (m, divisors)
    return tuple(found[m] for m in sorted(found))


def smallest_with_shape(shape):
    bound = 1 << leaves(shape)
    while True:
        candidates.cache_clear()
        result = candidates(shape, bound, 0)
        if result:
            return result[0][0]
        bound *= 2


def solve():
    total = 0
    for n in range(2, 32):
        double_factorial = 1
        for k in range(n, 0, -2):
            double_factorial *= k
        m_n = smallest_with_shape(shape_of(double_factorial))
        candidates.cache_clear()
        if n == 9:
            assert m_n == 72
        total += m_n
    print(total)
    return total


if __name__ == "__main__":
    solve()
