"""Problem 347: Sum over prime pairs of the largest integer below a bound divisible only by those primes.
https://projecteuler.net/problem=347
Approach: For each smaller prime, large partner primes can occur only to the first power, so the optimum is the partner times the largest power of the smaller prime that fits; small partners are checked directly over all exponents.
"""
import bisect
import numpy as np


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(n**0.5) + 1):
        if sieve[p]:
            sieve[p * p:n + 1:p] = b"\x00" * (((n - p * p) // p) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def S(N):
    primes = primes_upto(N // 2)
    prime_array = np.array(primes, dtype=np.int64)
    threshold = int((N // 2) ** 0.5)
    total = 0
    for p in primes:
        if p * p > N:
            break
        q_max = N // p
        # Small q: brute force over exponents.
        small_q = primes[bisect.bisect_right(primes, p):bisect.bisect_right(primes, min(q_max, threshold))]
        for q in small_q:
            best = 0
            pa = p
            while pa * q <= N:
                qb = q
                while qb * q <= N // pa:
                    qb *= q
                best = max(best, pa * qb)
                pa *= p
            total += best
        # Large q: q^2 > N/2 >= N/pa, so exponent of q is 1.
        lo = bisect.bisect_right(primes, max(p, threshold))
        hi = bisect.bisect_right(primes, q_max)
        if lo < hi:
            q_values = prime_array[lo:hi]
            powers = []
            pa = p
            while pa <= q_max:
                powers.append(pa)
                pa *= p
            powers = np.array(powers, dtype=np.int64)
            idx = np.searchsorted(powers, N // q_values, side="right") - 1
            total += int(np.sum(q_values * powers[idx]))
    return total


def solve():
    return S(10_000_000)


if __name__ == "__main__":
    print(solve())
