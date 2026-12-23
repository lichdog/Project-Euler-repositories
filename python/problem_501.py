"""Problem 501: Count of integers up to 10^12 with exactly eight divisors.
https://projecteuler.net/problem=501
Approach: Eight divisors means the number is p^7, p^3 q, or pqr for distinct primes.  Each case is a sum of prime-counting values pi(x) at arguments N/(pq) and similar, supplied for all needed x by a Min_25 sieve.
"""
import math

import numpy as np


def prime_counting(N):
    """Return (pi, primes, pi_small) with pi(x) fast for x <= N."""
    S = math.isqrt(N)
    sieve = bytearray(b"\x01") * (S + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(S ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((S - i * i) // i + 1)
    primes = [i for i in range(2, S + 1) if sieve[i]]
    pi_small = np.cumsum(np.frombuffer(sieve, dtype=np.uint8)).astype(np.int64)
    small = np.arange(S + 1, dtype=np.int64) - 1
    small[0] = 0
    idx = np.arange(S + 1, dtype=np.int64)
    large = np.where(idx > 0, N // np.maximum(idx, 1) - 1, 0).astype(np.int64)
    for p in primes:
        if p * p > N:
            break
        imax = min(S, N // (p * p))
        if imax >= 1:
            i = np.arange(1, imax + 1, dtype=np.int64)
            ip = i * p
            src = np.empty(imax, dtype=np.int64)
            mask = ip <= S
            src[mask] = large[ip[mask]]
            if not mask.all():
                src[~mask] = small[N // ip[~mask]]
            large[1:imax + 1] -= src - pi_small[p - 1]
        if p * p <= S:
            x = np.arange(p * p, S + 1, dtype=np.int64)
            small[p * p:] -= small[x // p] - pi_small[p - 1]

    def pi(x):
        if x <= S:
            return int(small[x])
        return int(large[N // x])

    return pi, primes, pi_small


def f(N):
    pi, primes, pi_small = prime_counting(N)
    total = 0
    # n = p q r with p < q < r.
    for index, p in enumerate(primes):
        if p ** 3 > N:
            break
        q_max = math.isqrt(N // p)
        for q in primes[index + 1:]:
            if q > q_max:
                break
            total += pi(N // (p * q)) - int(pi_small[q])
    # n = p^3 q with q != p: subtract the q = p terms (p^4 <= N).
    for p in primes:
        if p ** 3 > N:
            break
        total += pi(N // (p ** 3))
    total -= pi(math.isqrt(math.isqrt(N)))
    # n = p^7.
    r = int(N ** (1 / 7))
    while (r + 1) ** 7 <= N:
        r += 1
    while r ** 7 > N:
        r -= 1
    total += pi(r)
    return total


def solve(N=10**12):
    return f(N)


if __name__ == "__main__":
    print(solve())
