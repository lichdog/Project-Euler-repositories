"""Problem 634: Numbers of the form a^2 b^3 with a, b > 1, up to 9*10^18.
https://projecteuler.net/problem=634
Approach: Such numbers are exactly the powerful numbers (every prime
exponent is 0 or at least 2) except those where every representation has
a = 1 or b = 1: squares of cubefree numbers (exponents only 2 or 4),
cubes of squarefree numbers (exponents only 3), and prime sixth powers.
Powerful numbers are counted by the unique form u^2 v^3 with v squarefree;
cubefree numbers by Mobius inversion over cubes; squarefree numbers by a
sieve.
"""
import math


def integer_cuberoot(n):
    r = round(n ** (1 / 3))
    while (r + 1) ** 3 <= n:
        r += 1
    while r**3 > n:
        r -= 1
    return r


def mobius_upto(limit):
    mu = [1] * (limit + 1)
    primes = []
    is_comp = [False] * (limit + 1)
    for i in range(2, limit + 1):
        if not is_comp[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > limit:
                break
            is_comp[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


def count_f(n):
    # Squarefree sieve up to n^(1/3).
    lim = integer_cuberoot(n)
    is_squarefree = bytearray(b"\x01") * (lim + 1)
    is_squarefree[0] = 0
    p = 2
    while p * p <= lim:
        step = p * p
        is_squarefree[step :: step] = b"\x00" * ((lim - step) // step + 1)
        p += 1
    powerful = 0
    squarefree_count = 0
    for v in range(1, lim + 1):
        if is_squarefree[v]:
            squarefree_count += 1
            powerful += math.isqrt(n // (v * v * v))
    # Cubefree y <= sqrt(n): sum_d mu(d) floor(sqrt(n) / d^3).
    root = math.isqrt(n)
    d_lim = integer_cuberoot(root)
    mu = mobius_upto(d_lim)
    cubefree = sum(mu[d] * (root // (d * d * d)) for d in range(1, d_lim + 1))
    # Prime sixth powers p^6 <= n.
    lim6 = int(round(n ** (1 / 6))) + 2
    while (lim6 + 1) ** 6 <= n:
        lim6 += 1
    while lim6**6 > n:
        lim6 -= 1
    sieve = bytearray(b"\x01") * (lim6 + 1)
    p6 = 0
    for i in range(2, lim6 + 1):
        if sieve[i]:
            p6 += 1
            if i * i <= lim6:
                sieve[i * i :: i] = b"\x00" * ((lim6 - i * i) // i + 1)
    # +1 restores the overlap at x = 1, counted in both excluded families.
    return powerful - cubefree - squarefree_count + 1 - p6


def solve():
    return count_f(9 * 10**18)


if __name__ == "__main__":
    print(solve())
