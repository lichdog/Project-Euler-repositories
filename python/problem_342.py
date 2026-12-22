"""Problem 342: Sum of n below 10^10 for which the totient of n^2 is a cube.
https://projecteuler.net/problem=342
Approach: Build n by prime factors in decreasing order, tracking modulo 3 the exponents contributed to phi(n^2) by the p-1 factors of chosen primes; a prime whose contributed exponent is nonzero is forced to appear later.
"""
import bisect
import math
import sys


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n**0.5) + 1):
        if sieve[p]:
            sieve[p * p:n + 1:p] = b"\x00" * (((n - p * p) // p) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def solve(limit=10**10):
    sys.setrecursionlimit(10000)
    primes = primes_upto(100_000)
    small_primes = primes_upto(1000)
    factor_cache = {}

    def factorize(n):
        if n not in factor_cache:
            result = []
            x = n
            for p in small_primes:
                if p * p > x:
                    break
                if x % p == 0:
                    count = 0
                    while x % p == 0:
                        x //= p
                        count += 1
                    result.append((p, count))
            if x > 1:
                result.append((x, 1))
            factor_cache[n] = result
        return factor_cache[n]

    total = 0

    def dfs(current, max_prime, contrib):
        nonlocal total
        if not contrib:
            if current > 1:
                total += current
            max_bad = 1
        else:
            max_bad = max(contrib)
        candidates = []
        if contrib:
            candidates.append(max_bad)
        bound = min(max_prime - 1, math.isqrt((limit - 1) // current))
        lo = bisect.bisect_right(primes, max_bad)
        hi = bisect.bisect_right(primes, bound)
        candidates.extend(primes[lo:hi][::-1])
        for q in candidates:
            c = contrib.get(q, 0)
            min_exponent = 2 if c == 0 else 3 if c == 1 else 1
            power = q**min_exponent
            while current * power < limit:
                new_contrib = dict(contrib)
                new_contrib.pop(q, None)
                for r, exponent in factorize(q - 1):
                    value = (new_contrib.get(r, 0) + exponent) % 3
                    if value:
                        new_contrib[r] = value
                    elif r in new_contrib:
                        del new_contrib[r]
                dfs(current * power, q, new_contrib)
                power *= q**3

    dfs(1, 100_001, {})
    return total


if __name__ == "__main__":
    print(solve())
