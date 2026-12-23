"""Smallest integer sharing a factor with every number up to 10^6 ending in 3.

https://projecteuler.net/problem=838

The optimum is squarefree; choose primes hitting every m <= N with
m = 3 (mod 10).  Primes ending in 3 are forced.  Primes ending in 1 are
never needed: dividing m by such a prime leaves a smaller number ending
in 3.  What remains, after removing forced and 1-ending factors, is:
choose p or q for every p = 7, q = 9 (mod 10) with pq <= N, and hit every
triple of 7-ending primes with product <= N.  If a is the smallest
7-ending prime not chosen, optimality forces all smaller 7-primes chosen,
exactly the 9-primes q <= N/a chosen, and a^3 > N.  Trying every such a
(and a = infinity) with prefix sums of log p gives the minimum log.

Answer: 250591.442792
"""
import math
from decimal import Decimal


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(n + 1) if sieve[i]]


def log_f(n):
    primes = primes_upto(n)
    forced = sum((Decimal(math.log(p)) for p in primes if p % 10 == 3),
                 Decimal(0))
    sevens = [p for p in primes if p % 10 == 7]
    nines = [p for p in primes if p % 10 == 9]
    pref7 = [Decimal(0)]
    for p in sevens:
        pref7.append(pref7[-1] + Decimal(math.log(p)))
    pref9 = [Decimal(0)]
    for p in nines:
        pref9.append(pref9[-1] + Decimal(math.log(p)))
    import bisect
    best = forced + pref7[-1]  # choose every 7-prime, no 9-primes
    for idx, a in enumerate(sevens):
        if a ** 3 <= n:
            continue
        cnt9 = bisect.bisect_right(nines, n // a)
        cand = forced + pref7[idx] + pref9[cnt9]
        if cand < best:
            best = cand
    return best


def solve():
    assert round(math.exp(float(log_f(40)))) == 897
    assert f"{log_f(2800):.6f}" == "715.019337"
    ans = f"{log_f(10 ** 6):.6f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
