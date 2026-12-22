"""Problem 362: Sum of counts of factorisations into squarefree factors.
https://projecteuler.net/problem=362
Approach: Numbers are built by their smallest prime factor, keeping only
the multiset of exponents chosen so far.  A remaining factor that is 1 or
prime is counted with prime counts from a Min_25 sieve; the factorisation
count for an exponent pattern is a knapsack DP over squarefree factor types.
"""
import math
import sys
from functools import lru_cache

import numpy as np

sys.setrecursionlimit(1000000)


def _prime_counts(n):
    """pi(v) for all v = floor(n/i), plus the primes up to sqrt(n)."""
    limit = math.isqrt(n)
    values = list(range(1, limit + 1))
    values += [n // i for i in range(limit, 0, -1) if n // i > limit]
    values = np.array(sorted(set(values)), dtype=np.int64)
    pi = values - 1
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = False
    primes = np.flatnonzero(sieve)
    index = {int(v): i for i, v in enumerate(values)}
    for p in primes:
        p = int(p)
        if p * p > n:
            break
        start = np.searchsorted(values, p * p)
        w = values[start:] // p
        idx = np.where(w <= limit, w - 1, len(values) - n // w)
        pi[start:] -= pi[idx] - pi[index[p - 1]]
    return values, pi.tolist(), [int(p) for p in primes], limit


def solve(n=10 ** 10):
    values, pi_list, primes, limit = _prime_counts(n)
    n_values = len(values)

    def pi_lookup(v):
        if v <= limit:
            return pi_list[v - 1] if v >= 1 else 0
        return pi_list[n_values - n // v]

    bell = [1]
    for i in range(1, 20):
        bell.append(sum(math.comb(i - 1, j) * bell[j] for j in range(i)))

    @lru_cache(maxsize=None)
    def fsf(pattern):
        """Factorisations into squarefree factors for an exponent pattern."""
        if not pattern:
            return 0
        if all(e == 1 for e in pattern):
            return bell[len(pattern)]
        k = len(pattern)
        dp = np.zeros(tuple(e + 1 for e in pattern), dtype=np.int64)
        dp[tuple([0] * k)] = 1
        for mask in range(1, 1 << k):
            min_e = min(pattern[i] for i in range(k) if mask >> i & 1)
            if min_e == 1:
                target = tuple(slice(1, None) if mask >> i & 1
                               else slice(None) for i in range(k))
                source = tuple(slice(0, -1) if mask >> i & 1
                               else slice(None) for i in range(k))
                dp[target] += dp[source]
            else:
                old = dp.copy()
                for t in range(1, min_e + 1):
                    target = tuple(slice(t, None) if mask >> i & 1
                                   else slice(None) for i in range(k))
                    source = tuple(slice(0, -t) if mask >> i & 1
                                   else slice(None) for i in range(k))
                    dp[target] += old[source]
        return int(dp[pattern])

    @lru_cache(maxsize=None)
    def total(v, j, pattern):
        """Sum over r <= v with prime factors beyond primes[j-1]."""
        pattern1 = pattern + (1,)
        result = fsf(pattern)
        if v >= 2:
            prime_count = pi_lookup(v) - j
            if prime_count > 0:
                result += prime_count * fsf(pattern1)
        idx = j
        while idx < len(primes):
            p = primes[idx]
            if p * p > v:
                break
            v1 = v // p
            if idx + 1 >= len(primes) or primes[idx + 1] ** 2 > v1:
                prime_count = pi_lookup(v1) - (idx + 1)
                if prime_count > 0:
                    result += prime_count * fsf(pattern + (1, 1))
            else:
                result += total(v1, idx + 1, pattern1) - fsf(pattern1)
            power = p * p
            e = 2
            while power <= v:
                lst = list(pattern)
                pos = 0
                while pos < len(lst) and lst[pos] >= e:
                    pos += 1
                lst.insert(pos, e)
                pattern_e = tuple(lst)
                ve = v // power
                if idx + 1 >= len(primes) or primes[idx + 1] ** 2 > ve:
                    result += fsf(pattern_e)
                    prime_count = pi_lookup(ve) - (idx + 1)
                    if prime_count > 0:
                        result += prime_count * fsf(pattern_e + (1,))
                else:
                    result += total(ve, idx + 1, pattern_e)
                if power > v // p:
                    break
                power *= p
                e += 1
            idx += 1
        return result

    return total(n, 0, ())


if __name__ == "__main__":
    print(solve())
