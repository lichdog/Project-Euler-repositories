"""Counting hybrid integers p^q q^p.

https://projecteuler.net/problem=800

Approach: p^q q^p <= N iff q ln p + p ln q <= ln N.  For each prime p,
the largest admissible prime q > p is found by binary search over a
sieved prime list (q up to about 1.6 * 10^7 for p = 2), and the primes
in (p, q_max] are counted.  The logarithmic inequality is never close
to equality at the boundary, so double precision is exact for the count.

Answer: 1412403576
"""

import bisect
import math


def primes_upto(n: int) -> list[int]:
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def C(log_limit: float) -> int:
    # upper bound for q (attained at p = 2): q ln 2 + 2 ln q <= log_limit
    q_hi = int(log_limit / math.log(2)) + 2
    primes = primes_upto(q_hi)
    logs = [math.log(p) for p in primes]
    total = 0
    for i, p in enumerate(primes):
        # smallest possible q is the next prime; if even q = p (limit)
        # fails, larger p only make it worse
        if 2 * p * logs[i] >= log_limit:
            break
        # binary search largest index j > i with
        # primes[j] * logs[i] + p * logs[j] <= log_limit
        lo, hi = i, len(primes) - 1
        # invariant: lo admissible (as q=p limit), hi maybe not
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if primes[mid] * logs[i] + p * logs[mid] <= log_limit:
                lo = mid
            else:
                hi = mid - 1
        total += lo - i
    return total


def solve() -> int:
    ans = C(800800 * math.log(800800))
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
