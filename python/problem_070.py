"""Value of n below 10^7 minimising n / phi(n) among n whose totient is a
digit permutation of n.

Approach: search products of two distinct large primes (and prime squares)
for a permutation totient with the smallest ratio. The best ratio found is
so close to 1 that every prime factor of any better n must exceed 1400
(since p/(p-1) alone would exceed the ratio), so such an n below 10^7 can
have at most two distinct prime factors, and with two it must be a product
of two distinct primes -- exactly the cases searched. The code asserts
these bounds, making the search exhaustive.
Answer: 8319823
"""
from fractions import Fraction


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


def solve():
    limit = 10_000_000
    primes = [p for p in primes_upto(10_000) if p >= 1000]
    best_n, best_ratio = None, None

    def consider(n, phi):
        nonlocal best_n, best_ratio
        if sorted(str(n)) == sorted(str(phi)):
            ratio = Fraction(n, phi)
            if best_ratio is None or ratio < best_ratio:
                best_n, best_ratio = n, ratio

    for i, p in enumerate(primes):
        if p * p < limit:
            consider(p * p, p * p - p)
        for q in primes[i + 1:]:
            if p * q >= limit:
                break
            consider(p * q, (p - 1) * (q - 1))

    # Any n beating best_ratio has all prime factors p with
    # p/(p-1) < best_ratio, i.e. p > 1/(best_ratio - 1).
    threshold = int(1 / (best_ratio - 1))
    assert threshold >= 1000, threshold
    assert threshold ** 3 >= limit  # at most two distinct prime factors
    return best_n


if __name__ == "__main__":
    print(solve())
