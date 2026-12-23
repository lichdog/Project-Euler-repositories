"""Problem 915: Sum over a,b<=10^8 of gcd(s(s(a)),s(s(b))) for s(1)=1, s(n+1)=(s(n)-1)^3+2, modulo 123456789.
Approach: Since s(m+k) is congruent to s(k) modulo s(m), gcd(s(m),s(n))=s(gcd(m,n)), so the summand depends only on d=gcd(a,b) through V_d=s(s(d)). Grouping by d gives coprime-pair counts from summatory totient (Du Jiao sieve); V_d modulo the modulus is eventually periodic in d with period 420, found from the cycle of the iteration modulo the modulus and modulo its period.
Answer: 55601924
Link: https://projecteuler.net/problem=915
"""
from functools import lru_cache

import numpy as np

MOD = 123456789


def _vd_values():
    """Return (small values V_1..V_4, one period of V_d for d>=5)."""
    seq = [None, 1]
    seen = {1: 1}
    x = 1
    while True:
        x = ((x - 1) ** 3 + 2) % MOD
        if x in seen:
            break
        seen[x] = len(seq)
        seq.append(x)
    mu = seen[x]
    lam = len(seq) - mu

    def vd(d):
        if d <= 3:
            return [None, 1, 2, 3][d]
        if d == 4:
            return seq[10]
        # s(d) modulo lam, by iterating the recurrence modulo lam.
        y = 1 % lam
        for _ in range(1, d):
            y = ((y - 1) ** 3 + 2) % lam
        return seq[mu + (y - mu) % lam]

    small = [None] + [vd(d) for d in range(1, 5)]
    period = [vd(d) for d in range(5, 5 + 420)]
    return small, period


def solve(n=10**8):
    small, period = _vd_values()
    cycle_sum = sum(period)
    pref = [0]
    for v in period:
        pref.append(pref[-1] + v)

    def sum_v(l, r):
        def prefix(k):
            if k < 5:
                return 0
            cnt = k - 5 + 1
            full, rem = divmod(cnt, 420)
            return full * cycle_sum + pref[rem]
        return prefix(r) - prefix(l - 1)

    # Summatory totient with phi prefix to 10^6 (numpy sieve).
    limit = 10**6
    is_p = np.ones(limit + 1, dtype=bool)
    is_p[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if is_p[i]:
            is_p[i * i::i] = False
    primes = np.flatnonzero(is_p)
    phi = np.arange(limit + 1, dtype=np.int64)
    for p in primes:
        phi[p::p] -= phi[p::p] // p
    phi_pref = np.cumsum(phi)

    @lru_cache(maxsize=None)
    def summatory_totient(m):
        if m <= limit:
            return int(phi_pref[m])
        res = m * (m + 1) // 2
        l = 2
        while l <= m:
            q = m // l
            r = m // q
            res -= (r - l + 1) * summatory_totient(q)
            l = r + 1
        return res

    total = 0
    for d in range(1, 5):
        if d <= n:
            coprime_pairs = 2 * summatory_totient(n // d) - 1
            total += small[d] * coprime_pairs
    l = 5
    while l <= n:
        q = n // l
        r = n // q
        coprime_pairs = 2 * summatory_totient(q) - 1
        total += sum_v(l, r) * coprime_pairs
        l = r + 1
    return total % MOD


if __name__ == "__main__":
    print(solve())
