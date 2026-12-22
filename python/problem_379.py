"""Problem 379: Sum over i <= 10^12 of the number of pairs x <= y with
lcm(x, y) = i.
https://projecteuler.net/problem=379
Approach: For i with prime exponents e_j, ordered pairs with lcm i
number prod(2 e_j + 1), and x = y = i is the only diagonal pair, so
the required sum is (H(N) + N) / 2 where H(N) = sum_{i<=N} h(i) for
the multiplicative h with h(p) = 3 and h(p^e) = 2e + 1.  H is evaluated
with a Min_25 sieve: first the prime sums 3*pi(v) for all distinct
values v = N // i by a vectorised sieve, then the standard recursion
over prime powers, with the range of primes above n^(1/3) (whose
subcalls are pure prime sums) summed by NumPy instead of looping.
"""
import bisect
import math
import sys

import numpy as np

sys.setrecursionlimit(10000)


def _summatory_h(n_max):
    limit = int(n_max ** 0.5)
    sieve = np.ones(limit + 1, bool)
    sieve[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.flatnonzero(sieve).astype(np.int64)

    vals = []
    lo = 1
    while lo <= n_max:
        q = n_max // lo
        vals.append(q)
        lo = n_max // q + 1
    vals = np.array(sorted(vals), dtype=np.int64)
    id_small = np.zeros(limit + 1, dtype=np.int64)
    id_large = np.zeros(limit + 1, dtype=np.int64)
    for i, v in enumerate(vals):
        if v <= limit:
            id_small[v] = i
        else:
            id_large[n_max // v] = i

    # prime_sum[v] = 3 * pi(v), sieved over the distinct quotients.
    prime_sum = 3 * (vals - 1)
    for p in primes:
        p = int(p)
        if p * p > n_max:
            break
        start = np.searchsorted(vals, p * p)
        q = vals[start:] // p
        idx = np.where(q <= limit,
                       id_small[np.minimum(q, limit)],
                       id_large[np.minimum(n_max // q, limit)])
        prime_sum[start:] -= prime_sum[idx] - prime_sum[id_small[p - 1]]

    primes_list = primes.tolist()
    ps_list = prime_sum.tolist()
    id_small_list = id_small.tolist()
    id_large_list = id_large.tolist()
    ps_small = [ps_list[id_small_list[x]] for x in range(limit + 1)]
    ps_before = [ps_small[p - 1] for p in primes_list]
    next_sq = [primes_list[k + 1] ** 2 if k + 1 < len(primes_list)
               else 10 ** 30 for k in range(len(primes_list))]
    ps_next = [ps_before[k + 1] if k + 1 < len(primes_list)
               else ps_small[limit] for k in range(len(primes_list))]
    ps_next_np = np.array(ps_next, dtype=np.int64)

    def prime_sum_of(n):
        if n <= limit:
            return ps_small[n]
        return ps_list[id_large_list[n_max // n]]

    def rec(n, j):
        # Sum of h(i) over i <= n, i > 1, with smallest prime factor
        # at least primes_list[j].
        result = prime_sum_of(n) - ps_before[j]
        cube = int(round(n ** (1 / 3)))
        while (cube + 1) ** 3 <= n:
            cube += 1
        while cube ** 3 > n:
            cube -= 1
        k_exp_end = bisect.bisect_right(primes_list, cube, j)
        for k in range(j, k_exp_end):
            p = primes_list[k]
            if p * p > n:
                break
            pe, e = p, 1
            while pe * p <= n:
                sub_n = n // pe
                if next_sq[k] > sub_n:
                    sub = prime_sum_of(sub_n) - ps_next[k]
                else:
                    sub = rec(sub_n, k + 1)
                result += (2 * e + 1) * sub + 2 * e + 3
                pe *= p
                e += 1
        # Primes p in (n^(1/3), sqrt(n)]: only e = 1 occurs and the
        # subcall is a prime sum, so sum the whole range at once.
        k_start = max(j, k_exp_end)
        k_end = bisect.bisect_right(primes_list, math.isqrt(n), k_start)
        if k_end > k_start:
            if k_end - k_start > 200:
                q = n // primes[k_start:k_end]
                idx = np.where(q <= limit,
                               id_small[np.minimum(q, limit)],
                               id_large[np.minimum(n_max // q, limit)])
                result += (3 * (int(np.sum(prime_sum[idx]))
                                - int(np.sum(ps_next_np[k_start:k_end])))
                           + 5 * (k_end - k_start))
            else:
                for k in range(k_start, k_end):
                    sub = prime_sum_of(n // primes_list[k]) - ps_next[k]
                    result += 3 * sub + 5
        return result

    return 1 + rec(n_max, 0)


def solve():
    n_max = 10 ** 12
    return (_summatory_h(n_max) + n_max) // 2


if __name__ == "__main__":
    print(solve())
