"""Problem 272: Sum n up to 10^11 with exactly 242 nontrivial modular cube roots of 1.
Approach: The total number of cube roots is 3^s, where s counts distinct prime
factors congruent to 1 mod 3 plus one if 9 divides n, so s must be 5.
Binomial moments over subsets of such primes (and the event 9|n) are summed
in vectorised blocks and inverted to isolate s=5.
Answer: 8495585919506151122
"""
from math import comb, isqrt

import numpy as np


def special_primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return np.array([i for i in range(limit + 1)
                     if sieve[i] and i % 3 == 1], dtype=np.int64)


PRIMES = special_primes(60_000_000)


def subset_sum(k, product_limit, limit, event_nine):
    states = [(1, 0)]
    for depth in range(k - 1):
        remaining = k - depth
        new_states = []
        for product, last in states:
            max_prime = int((product_limit / product) ** (1 / remaining)) + 2
            lo = np.searchsorted(PRIMES, last, side="right")
            hi = np.searchsorted(PRIMES, max_prime, side="right")
            for p in PRIMES[lo:hi].tolist():
                if remaining > 1 and product * p ** remaining > product_limit:
                    break
                new_states.append((product * p, p))
        states = new_states
    total = 0
    for product, last in states:
        lo = np.searchsorted(PRIMES, last, side="right")
        hi = np.searchsorted(PRIMES, product_limit // product, side="right")
        if hi <= lo:
            continue
        products = product * PRIMES[lo:hi]
        if event_nine:
            y = 9 * products
            x = limit // y
            term = y * x * (x + 1) // 2
        else:
            x = limit // products
            term = products * (x * (x + 1) // 2)
        total += (int(np.sum(term >> 32)) << 32) + int(
            np.sum(term & 0xFFFFFFFF))
    return total


def solve():
    limit = 10 ** 11
    moments = {}
    for k in range(5, 9):
        total = subset_sum(k - 1, limit // 9, limit, True)
        if k <= 7:
            total += subset_sum(k, limit, limit, False)
        moments[k] = total
    return sum(((-1) ** (k - 5)) * comb(k, 5) * moments[k]
               for k in range(5, 9))


if __name__ == "__main__":
    print(solve())
