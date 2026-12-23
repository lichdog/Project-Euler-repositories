"""Problem 615: Millionth integer with at least a million prime factors,
modulo 123454321.
https://projecteuler.net/problem=615
Approach: Write such an integer as 2^(K+e-s) * M with K = 10^6, M odd
with s prime factors and e >= 0 extra factors beyond K. Its ratio to 2^K
is V = M / 2^(s-e), so ordering the integers is ordering the values V.
Counting V <= R reduces, for each s and e, to counting odd M with s prime
factors below R*2^(s-e), done by recursion on the smallest prime factor
with prime counts for the last factor. This brackets the millionth V in a
short interval; all candidates in the interval are then enumerated and
sorted exactly as fractions.
"""
import bisect
from fractions import Fraction
from functools import lru_cache

_ODD_PRIMES = None


def _odd_primes():
    global _ODD_PRIMES
    if _ODD_PRIMES is None:
        limit = 1_000_000
        sieve = bytearray(b"\x01") * (limit + 1)
        sieve[0:2] = b"\x00\x00"
        for i in range(2, int(limit**0.5) + 1):
            if sieve[i]:
                sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
        _ODD_PRIMES = [i for i in range(3, limit + 1, 2) if sieve[i]]
    return _ODD_PRIMES


def _pow_le(a, e, num, den):
    """True if a^e * den <= num."""
    result = den
    for _ in range(e):
        result *= a
        if result > num:
            return False
    return True


@lru_cache(maxsize=None)
def _count_omega(s, num, den, idx):
    """Odd M with s prime factors, M <= num/den, factors >= odd_primes[idx]."""
    primes = _odd_primes()
    if s == 0:
        return 1 if num >= den else 0
    if s == 1:
        return bisect.bisect_right(primes, num // den) - idx
    total = 0
    i = idx
    while i < len(primes):
        p = primes[i]
        if not _pow_le(p, s, num, den):
            break
        total += _count_omega(s - 1, num, den * p, i)
        i += 1
    return total


def _s_e_pairs(bound):
    """(s, e) with 2^e * (3/2)^s <= bound."""
    s = 0
    while s == 0 or 3**s <= bound * 2**s:
        e = 0
        while (2**e) * (3**s) <= bound * 2**s:
            yield s, e
            e += 1
        s += 1


def count_le(bound):
    """Number of values V <= bound (bound a nonnegative integer)."""
    if bound <= 0:
        return 0
    total = 0
    for s, e in _s_e_pairs(bound):
        t = s - e
        num = bound * 2**t if t >= 0 else bound
        den = 1 if t >= 0 else 2 ** (-t)
        total += _count_omega(s, num, den, 0)
    return total


def _candidates(lo, hi):
    """All (V, M, s, e) with lo < V <= hi."""
    primes = _odd_primes()
    found = []
    for s, e in _s_e_pairs(hi):
        t = s - e
        l_num = lo * 2**t if t >= 0 else lo
        l_den = 1 if t >= 0 else 2 ** (-t)
        u_num = hi * 2**t if t >= 0 else hi
        u_den = 1 if t >= 0 else 2 ** (-t)

        def value(m):
            return Fraction(m, 2**t) if t >= 0 else Fraction(m * 2 ** (-t))

        def enumerate_m(remaining, prod, idx):
            if remaining == 0:
                if l_num < prod * l_den and prod * u_den <= u_num:
                    found.append((value(prod), prod, s, e))
                return
            if remaining == 1:
                p_low = l_num // (l_den * prod)
                p_high = u_num // (u_den * prod)
                i = bisect.bisect_right(primes, max(p_low, primes[idx] - 1))
                while i < len(primes) and primes[i] <= p_high:
                    m = prod * primes[i]
                    found.append((value(m), m, s, e))
                    i += 1
                return
            i = idx
            while i < len(primes):
                p = primes[i]
                if not _pow_le(p, remaining, u_num, u_den * prod):
                    break
                enumerate_m(remaining - 1, prod * p, i)
                i += 1

        enumerate_m(s, 1, 0)
    return found


def kth_value(rank):
    """The rank-th smallest V, as (V, M, s, e)."""
    lo, hi = 50_000, 100_000
    count_lo, count_hi = count_le(lo), count_le(hi)
    while count_lo >= rank:
        hi, count_hi = lo, count_lo
        lo //= 2
        count_lo = count_le(lo)
    while count_hi < rank:
        lo, count_lo = hi, count_hi
        hi *= 2
        count_hi = count_le(hi)
    while hi - lo > 2000:
        mid = (lo + hi) // 2
        count_mid = count_le(mid)
        if count_mid < rank:
            lo, count_lo = mid, count_mid
        else:
            hi, count_hi = mid, count_mid
    candidates = sorted(_candidates(lo, hi))
    assert len(candidates) == count_hi - count_lo
    return candidates[rank - count_lo - 1]


def solve():
    _, m, s, e = kth_value(1_000_000)
    mod = 123_454_321
    return pow(2, 1_000_000 + e - s, mod) * (m % mod) % mod


if __name__ == "__main__":
    print(solve())
