"""Problem 229: Count numbers up to 2*10^9 representable in all four forms x^2+y^2, x^2+2y^2, x^2+3y^2 and x^2+7y^2 with positive x and y.
Approach: With zero allowed, the four representation conditions together say that in n = a*b^2 with a squarefree, every prime factor of a is 1 mod 24 with residue 1, 2 or 4 mod 7. Summing floor(sqrt(N/a)) over such a (products of at most three of those primes) counts those n; then subtract the perfect squares that fail a positive representation in some form, checked from the factorisation of the root.
Answer: 11325263
"""
import bisect
import math

import numpy as np

def good_primes(limit):
    """Primes p <= limit with p = 1 (mod 24) and p mod 7 in {1, 2, 4}."""
    # Sieve only the candidates 24k+1.
    count = (limit - 1) // 24 + 1
    is_prime = np.ones(count, dtype=bool)
    is_prime[0] = False
    root = int(limit ** 0.5)
    small = bytearray(b"\x01") * (root + 1)
    small[0:2] = b"\x00\x00"
    for i in range(2, int(root ** 0.5) + 1):
        if small[i]:
            small[i * i::i] = b"\x00" * len(small[i * i::i])
    for p in range(5, root + 1):
        if not small[p]:
            continue
        # Solve 24k+1 = 0 (mod p), starting from k with 24k+1 >= p^2.
        k0 = (-pow(24, -1, p)) % p
        k_min = (p * p - 1 + 23) // 24
        if k_min > k0:
            k0 += (k_min - k0 + p - 1) // p * p
        is_prime[k0::p] = False
    primes = 24 * np.flatnonzero(is_prime).astype(np.int64) + 1
    residues = primes % 7
    return primes[(residues == 1) | (residues == 2) | (residues == 4)]

def sum_floor_sqrt(values, limit):
    """Sum of floor(sqrt(limit / a)) over a sorted array of a values."""
    if len(values) == 0:
        return 0
    total = 0
    k = 1
    while True:
        bound = limit // (k * k)
        if bound < values[0]:
            break
        total += int(np.searchsorted(values, bound, side="right"))
        k += 1
    return total

def failing_squares(limit):
    """Count t with t^2 <= limit failing a positive representation."""
    root = int(limit ** 0.5)
    spf = list(range(root + 1))
    for i in range(2, int(root ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, root + 1, i):
                if spf[j] == j:
                    spf[j] = i
    failing = 0
    for t in range(1, root + 1):
        x = t
        factors = []
        while x > 1:
            p = spf[x]
            exponent = 0
            while x % p == 0:
                x //= p
                exponent += 1
            factors.append((p, exponent))
        primes = [p for p, _ in factors]
        two_exponent = factors[0][1] if primes and primes[0] == 2 else 0
        ok = (
            any(p % 4 == 1 for p in primes)
            and any(p % 8 in (1, 3) for p in primes)
            and (t % 2 == 0 or any(p % 3 == 1 for p in primes))
            and (two_exponent >= 2 or any(
                p != 7 and p % 2 == 1 and pow(-7, (p - 1) // 2, p) == 1
                for p in primes))
        )
        if not ok:
            failing += 1
    return failing

def solve(limit=2_000_000_000):
    primes = good_primes(limit)
    prime_list = primes.tolist()
    total = int(limit ** 0.5)  # a = 1
    total += sum_floor_sqrt(primes, limit)
    # Products of two distinct good primes.
    pair_parts = []
    for i, p in enumerate(prime_list):
        if p * p >= limit:
            break
        j = bisect.bisect_right(prime_list, limit // p)
        if j > i + 1:
            pair_parts.append(p * primes[i + 1:j])
    if pair_parts:
        pairs = np.sort(np.concatenate(pair_parts))
        total += sum_floor_sqrt(pairs, limit)
    # Products of three distinct good primes (four never fit).
    triples = []
    for i, p in enumerate(prime_list):
        if p ** 3 >= limit:
            break
        for j in range(i + 1, len(prime_list)):
            q = prime_list[j]
            if p * q * q >= limit:
                break
            r_max = bisect.bisect_right(prime_list, limit // (p * q))
            triples.extend(p * q * prime_list[k] for k in range(j + 1, r_max))
    if triples:
        total += sum_floor_sqrt(np.array(sorted(triples), dtype=np.int64), limit)
    return total - failing_squares(limit)

if __name__ == "__main__":
    print(solve())
