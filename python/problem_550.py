"""Problem 550: Winning positions in the divisor-splitting game with 10^7 piles of size 2..10^7, modulo 987654321.
https://projecteuler.net/problem=550
Approach: A pile's Grundy number depends only on Omega, its total prime factor count, since a move chooses two proper divisors; count piles by Grundy value via segmented factorisation, then count xor-zero tuples with the Walsh-Hadamard transform.
"""
import numpy as np

MOD = 987_654_321


def grundy_table(max_omega):
    table = [0] * (max_omega + 1)
    for t in range(2, max_omega + 1):
        reachable = {table[i] ^ table[j] for i in range(1, t) for j in range(1, t)}
        g = 0
        while g in reachable:
            g += 1
        table[t] = g
    return table


def omega_counts(limit):
    """Counts of integers in [2, limit] by total prime factor count."""
    # Primes up to sqrt(limit) by a simple sieve.
    root = int(limit**0.5) + 1
    sieve = bytearray(b"\x01") * (root + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(root**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((root - i * i) // i + 1)
    primes = [i for i in range(2, root + 1) if sieve[i]]

    counts = np.zeros(64, dtype=np.int64)
    block = 1_000_000
    for lo in range(2, limit + 1, block):
        hi = min(limit + 1, lo + block)
        rem = np.arange(lo, hi, dtype=np.int64)
        omega = np.zeros(hi - lo, dtype=np.int64)
        for p in primes:
            start = (-lo) % p
            idx = np.arange(start, hi - lo, p)
            vals = rem[idx]
            # Every such entry is divisible by p at least once.
            active = idx
            active_vals = vals
            while active.size:
                omega[active] += 1
                active_vals = active_vals // p
                rem[active] = active_vals
                mask = active_vals % p == 0
                active = active[mask]
                active_vals = active_vals[mask]
        omega += rem > 1  # a remaining factor is prime
        counts += np.bincount(omega, minlength=64)
    return counts


def f(n, k):
    counts = omega_counts(n)
    max_omega = int(np.nonzero(counts)[0].max())
    table = grundy_table(max_omega)
    by_grundy = {}
    for omega in range(1, max_omega + 1):
        if counts[omega]:
            g = table[omega]
            by_grundy[g] = by_grundy.get(g, 0) + int(counts[omega])
    size = 1
    while size <= max(by_grundy):
        size *= 2
    # Number of k-tuples with xor 0 is (1/size) * sum_s lambda_s^k, where
    # lambda_s = sum_g c_g (-1)^{popcount(s & g)}.  Work modulo MOD*size so
    # the final division by size is exact before reducing modulo MOD.
    big_mod = MOD * size
    xor_zero = 0
    for s in range(size):
        lam = sum(
            c if bin(s & g).count("1") % 2 == 0 else -c
            for g, c in by_grundy.items()
        )
        xor_zero = (xor_zero + pow(lam, k, big_mod)) % big_mod
    xor_zero //= size
    return (pow(n - 1, k, MOD) - xor_zero) % MOD


def solve():
    return f(10**7, 10**7)


if __name__ == "__main__":
    print(solve())
