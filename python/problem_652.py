"""Problem 652: Distinct values of a proto-logarithmic function up to 10^18.
https://projecteuler.net/problem=652
Approach: A pair (m, n) with m, n powers of one base gives a rational class
determined by the reduced exponent ratio.  Every other class is determined
by its primitive pair (a, b), obtained by removing the largest common power
from both entries.  Primitive pairs are counted by Moebius inversion over
the common power, primitive same-base pairs are subtracted, and the
rational classes (reduced ratios with both parts at most 59) are added.
"""
import math

LIMIT = 10**18


def mobius_upto(n):
    mu = [0] * (n + 1)
    primes, composite = [], [False] * (n + 1)
    mu[1] = 1
    for i in range(2, n + 1):
        if not composite[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            composite[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


MU = mobius_upto(100)


def iroot(n, k):
    x = int(round(n ** (1.0 / k))) if n < 10**15 else int(n ** (1.0 / k))
    while (x + 1) ** k <= n:
        x += 1
    while x**k > n:
        x -= 1
    return x


def primitive_count(x):
    """Integers in [2, x] that are not perfect powers."""
    if x < 2:
        return 0
    total, k = 0, 1
    while 2**k <= x:
        if MU[k]:
            total += MU[k] * (iroot(x, k) - 1)
        k += 1
    return total


def distinct_values(n):
    max_exp = n.bit_length() - 1
    while 2 ** (max_exp + 1) <= n:
        max_exp += 1
    while 2**max_exp > n:
        max_exp -= 1
    rational = sum(
        1
        for p in range(1, max_exp + 1)
        for q in range(1, max_exp + 1)
        if math.gcd(p, q) == 1
    )
    primitive_pairs, k = 0, 1
    while 2**k <= n:
        if MU[k]:
            primitive_pairs += MU[k] * (iroot(n, k) - 1) ** 2
        k += 1
    # Primitive same-base pairs c^e, c^f with c primitive and gcd(e, f) = 1,
    # grouped by l = max exponent with c^l <= n.
    same_base = 0
    for ell in range(1, max_exp + 1):
        coprime = sum(
            1
            for e in range(1, ell + 1)
            for f in range(1, ell + 1)
            if math.gcd(e, f) == 1
        )
        count_c = primitive_count(iroot(n, ell)) - primitive_count(iroot(n, ell + 1))
        same_base += count_c * coprime
    return rational + primitive_pairs - same_base


def solve(n=LIMIT):
    return distinct_values(n) % 1_000_000_000


if __name__ == "__main__":
    print(solve())
