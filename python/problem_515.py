"""Problem 515: D(10^9, 10^5, 10^5), iterated prefix sums of modular inverses.
https://projecteuler.net/problem=515
Approach: Expanding the k-fold prefix sum at n = p-1 and simplifying the binomial coefficient divided by the index collapses the sum to 1/(k-1) modulo p; sieve the primes in the interval and add the least residues of that inverse.
"""


def primes_in_interval(lo, hi):
    """Primes p with lo <= p < hi, by a segmented sieve."""
    import math
    limit = int(math.isqrt(hi - 1)) + 1
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((limit - i * i) // i + 1)
    segment = bytearray(b"\x01") * (hi - lo)
    for p in range(2, limit + 1):
        if sieve[p]:
            start = max(p * p, (lo + p - 1) // p * p)
            if start < hi:
                segment[start - lo::p] = b"\x00" * ((hi - 1 - start) // p + 1)
    return [lo + i for i, is_p in enumerate(segment) if is_p and lo + i >= 2]


def D(a, b, k):
    # d(p, p-1, k) mod p = 1/(k-1) mod p for 1 < k < p (see docstring);
    # the k = 1 case is sum of inverses = 0 mod p for p > 2.
    total = 0
    for p in primes_in_interval(a, a + b):
        if k == 1:
            continue
        total += pow(k - 1, -1, p)
    return total


def solve():
    return D(10**9, 10**5, 10**5)


if __name__ == "__main__":
    print(solve())
