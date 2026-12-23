"""Problem 560: Losing positions in coprime Nim with ten million piles.
https://projecteuler.net/problem=560
Approach: The Grundy number of a pile is 0 for even sizes, 1 for size 1, and pi(p) for odd sizes with smallest prime factor p; counting xor-zero tuples is then a Walsh-Hadamard transform of the Grundy frequencies.
"""
import numpy as np

MOD = 1_000_000_007


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, is_p in enumerate(sieve) if is_p]


def grundy_counts(n):
    """Frequencies of Grundy numbers for pile sizes 1..n-1."""
    primes = primes_upto(n - 1)
    counts = np.zeros(len(primes) + 2, dtype=np.int64)
    counts[0] = (n - 1) // 2  # even pile sizes
    if n > 1:
        counts[1] = 1  # pile of size 1
    # Odd sizes above 1, grouped by smallest prime factor.  Sieve out
    # multiples of each odd prime in increasing order; once p^2 >= n the
    # remaining odd numbers are primes, each contributing one pile.
    remaining = np.ones(n, dtype=bool)
    remaining[0::2] = False
    if n > 1:
        remaining[1] = False
    for index, p in enumerate(primes):
        if p == 2:
            continue
        if p * p >= n:
            for j in range(index, len(primes)):
                counts[j + 1] += 1
            break
        counts[index + 1] += int(np.count_nonzero(remaining[p::p]))
        remaining[p::p] = False
    return counts


def solve(n=10**7, k=10**7):
    counts = grundy_counts(n)
    size = 1
    while size < len(counts):
        size *= 2
    a = np.zeros(size, dtype=np.int64)
    a[: len(counts)] = counts
    # Walsh-Hadamard transform: a[chi] = sum_v counts[v] (-1)^(chi.v).
    h = 1
    while h < size:
        a = a.reshape(-1, 2 * h)
        x = a[:, :h].copy()
        y = a[:, h:].copy()
        a[:, :h] = x + y
        a[:, h:] = x - y
        a = a.reshape(size)
        h *= 2
    total = sum(pow(int(s) % MOD, k, MOD) for s in a) % MOD
    return total * pow(size, MOD - 2, MOD) % MOD


if __name__ == "__main__":
    print(solve())
