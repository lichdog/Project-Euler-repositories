"""Problem 517: Sum of G(p) over primes 10^7 < p < 10010000, modulo 1000000007.
https://projecteuler.net/problem=517
Approach: Unrolling the recursion g_a(x) = g_a(x-1) + g_a(x-a) with a = sqrt(p) and grouping paths by the number j of a-steps telescopes to G(p) = sum_j C(floor(p - j sqrt(p)) + j, j); evaluate all binomials from factorials swept once up to 10^7.
"""
import math

MOD = 1_000_000_007


def primes_between(lo, hi):
    sieve = bytearray(b"\x01") * hi
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((hi - 1 - i * i) // i + 1)
    return [i for i in range(lo + 1, hi) if sieve[i]]


def terms(p):
    """Pairs (N, j) with term C(N, j) in the sum for G(p)."""
    root = math.isqrt(p)
    out = []
    j = 0
    while True:
        # floor(p - j*sqrt(p)): j*sqrt(p) is irrational for j >= 1, and
        # floor(j*sqrt(p)) = isqrt(j*j*p) exactly.
        rest = p - math.isqrt(j * j * p) - (1 if j else 0)
        if rest < 0:
            break
        out.append((rest + j, j))
        j += 1
        if j > root + 1:
            break
    return out


def solve(lo=10**7, hi=10010000):
    all_terms = []
    for p in primes_between(lo, hi):
        all_terms.extend(terms(p))
    max_n = max(n for n, _ in all_terms)
    # Factorials and inverse factorials as compact arrays.
    from array import array
    fact = array("I", [1]) * (max_n + 1)
    f = 1
    for i in range(2, max_n + 1):
        f = f * i % MOD
        fact[i] = f
    inv_fact = array("I", [1]) * (max_n + 1)
    f = pow(fact[max_n], MOD - 2, MOD)
    inv_fact[max_n] = f
    for i in range(max_n, 1, -1):
        f = f * i % MOD
        inv_fact[i - 1] = f
    total = 0
    for n, j in all_terms:
        total = (total + fact[n] * inv_fact[j] % MOD * inv_fact[n - j]) % MOD
    return total


if __name__ == "__main__":
    print(solve())
