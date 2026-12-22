"""Problem 386: Sum over n <= 10^8 of the maximum antichain size in the divisor lattice of n.
https://projecteuler.net/problem=386
Approach: By Sperner's theorem for a product of chains, the largest
antichain is the largest rank, where rank is the total number of prime
factors with multiplicity.  If n has prime exponents e_i, the rank sizes
are the coefficients of prod_i (1 + x + ... + x^{e_i}), so the answer
depends only on the multiset of exponents.  That multiset is encoded in
mixed radix for every n <= 10^8 using smallest prime factors and the
recurrence key(n) = key(n/p^e) + code(e) for p the smallest prime factor,
processed in dyadic blocks so key(n/p^e) is already known.  Equal keys
are then grouped and each pattern evaluated once.
"""
from collections import Counter

import numpy as np


def _sum_antichain(n_max):
    # Primes up to sqrt(n_max) and smallest prime factors.
    lim = int(n_max ** 0.5) + 1
    sieve = np.ones(lim + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, lim + 1):
        if sieve[i]:
            sieve[i * i :: i] = False
    primes = np.flatnonzero(sieve)[::-1]

    # Mixed-radix code: digit e counts prime factors occurring with
    # exponent exactly e.  Its radix is one more than the maximum
    # possible such count, from the product of the first primes.
    first_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    radices = []
    code = [0] * 27
    mult = 1
    for e in range(1, 27):
        prod = 1
        cnt = 0
        for p in first_primes:
            if prod * p ** e <= n_max:
                prod *= p ** e
                cnt += 1
            else:
                break
        radices.append(cnt + 1)
        code[e] = mult
        mult *= cnt + 1
    code_arr = np.array(code, dtype=np.int64)

    key = np.zeros(n_max + 1, dtype=np.int64)
    lo = 2
    while lo <= n_max:
        hi = min(lo * 2, n_max + 1)
        for start in range(lo, hi, 2_000_000):
            end = min(start + 2_000_000, hi)
            n = np.arange(start, end, dtype=np.int32)
            # Smallest prime factors for this chunk only, to save memory:
            # assign primes in decreasing order so the smallest wins.
            p = np.zeros(end - start, dtype=np.int32)
            for prime in primes:
                prime = int(prime)
                offset = (-start) % prime
                p[offset::prime] = prime
            prime_mask = p == 0
            p[prime_mask] = n[prime_mask]
            m = n // p
            e = np.ones(len(n), dtype=np.int32)
            idx = np.flatnonzero(m % p == 0)
            while len(idx):
                e[idx] += 1
                m[idx] //= p[idx]
                idx = idx[m[idx] % p[idx] == 0]
            key[start:end] = key[m] + code_arr[e]
        lo = hi

    counter = Counter()
    for start in range(1, n_max + 1, 10_000_000):
        vals, counts = np.unique(
            key[start : min(start + 10_000_000, n_max + 1)], return_counts=True
        )
        for v, c in zip(vals.tolist(), counts.tolist()):
            counter[v] += c

    total = 0
    for keyval, count in counter.items():
        poly = [1]
        kk = keyval
        for e in range(1, 27):
            r = radices[e - 1]
            c = kk % r
            kk //= r
            for _ in range(c):
                new = [0] * (len(poly) + e)
                for i, a in enumerate(poly):
                    for j in range(e + 1):
                        new[i + j] += a
                poly = new
        total += count * max(poly)
    return total


def solve():
    return _sum_antichain(10 ** 8)


if __name__ == "__main__":
    print(solve())
