"""Problem 319: Number of bounded sequences of length 10^10, modulo 10^9. https://projecteuler.net/problem=319
Approach: Such a sequence is floor(r^i) for a unique interval of r in (2,3), so the count is one plus the number of breakpoints k^(1/i) in (2,3).  Mobius inversion over the exponent gcd of k turns this into a sum involving Mertens values M(10^10/j), which are obtained from a sieve up to 5*10^6 plus the grouping recursion, and the remaining sum is grouped by the value of floor(10^10/j).
Answer: 268457129
"""
import numpy as np
from math import isqrt

MOD = 10 ** 9

def _mu_upto(limit):
    is_p = bytearray(b"\x01") * (isqrt(limit) + 1)
    is_p[:2] = b"\x00\x00"
    for p in range(2, isqrt(isqrt(limit)) + 1):
        if is_p[p]:
            is_p[p * p::p] = b"\x00" * len(is_p[p * p::p])
    primes = [i for i in range(2, isqrt(limit) + 1) if is_p[i]]
    omega = np.zeros(limit + 1, dtype=np.int8)
    squarefree = np.ones(limit + 1, dtype=bool)
    rem = np.arange(limit + 1, dtype=np.int64)
    for p in primes:
        omega[p::p] += 1
        if p * p <= limit:
            squarefree[p * p::p * p] = False
        power = p
        while power <= limit:
            rem[power::power] //= p
            if power > limit // p:
                break
            power *= p
    omega += rem > 1
    mu = np.where(squarefree, np.where(omega % 2 == 0, 1, -1), 0)
    mu[0] = 0
    return mu.astype(np.int64)

def _mertens(n, v0):
    """Return (prefix Mertens up to v0, dict of Mertens at n//i > v0)."""
    pref = np.cumsum(_mu_upto(v0))
    values = sorted({n // i for i in range(1, n // v0 + 1) if n // i > v0})
    big = {}
    for v in values:
        s = isqrt(v)
        # Sum_{l=2}^v M(v//l), split at l = s.
        ell = np.arange(2, s + 1, dtype=np.int64)
        quotients = v // ell
        small = quotients <= v0
        sum1 = int(np.sum(pref[quotients[small]]))
        for q in quotients[~small]:
            sum1 += big[int(q)]
        qmax = v // (s + 1)
        q = np.arange(1, qmax + 1, dtype=np.int64)
        counts = v // q - np.maximum(s, v // (q + 1))
        sum2 = int(np.sum(pref[q] * counts))
        big[v] = 1 - sum1 - sum2
    return pref, big

def solve(n=10 ** 10):
    v0 = min(n, 5000000)
    pref, big = _mertens(n, v0)

    def mertens(x):
        return int(pref[x]) if x <= v0 else big[x]

    total = 1
    lo = 1
    while lo <= n:
        q = n // lo
        hi = n // q
        # Sum_{j=lo}^{hi} (3^j - 2^j - 1) modulo MOD; the division by 2
        # in the geometric series for 3^j is done modulo 2*MOD.
        geom3 = (pow(3, hi + 1, 2 * MOD) - pow(3, lo, 2 * MOD)) % (2 * MOD) // 2
        geom2 = (pow(2, hi + 1, MOD) - pow(2, lo, MOD)) % MOD
        geom = (geom3 - geom2 - (hi - lo + 1)) % MOD
        total = (total + geom * mertens(q)) % MOD
        lo = hi + 1
    return total

if __name__ == "__main__":
    print(solve())
