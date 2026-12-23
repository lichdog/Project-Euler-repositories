"""Problem 548: Sum of n <= 10^16 whose number of gozinta chains g(n) equals n.
https://projecteuler.net/problem=548
Approach: g(n) depends only on the multiset of exponents in n's factorisation; enumerate every exponent pattern whose smallest realisation is at most 10^16, compute g for the pattern by inclusion-exclusion over chain steps, and keep patterns where g itself has that pattern.
"""
from math import comb, gcd

LIMIT = 10**16
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def patterns():
    result = []

    def rec(idx, max_exp, current, value):
        if current:
            result.append(tuple(current))
        if idx >= len(PRIMES):
            return
        p = PRIMES[idx]
        v = value
        for e in range(1, max_exp + 1):
            v *= p
            if v > LIMIT:
                break
            current.append(e)
            rec(idx + 1, e, current, v)
            current.pop()

    rec(0, 60, [], 1)
    return result


def chain_count(exp):
    """Number of chains from 1 to a number with these exponents.

    A chain is a sequence of nonempty exponent-increment vectors summing to
    exp.  Sequences of s blocks are counted by inclusion-exclusion over
    empty blocks: prod_i C(e_i + r - 1, r - 1) distributes the exponents
    among r blocks.
    """
    total_exp = sum(exp)
    prod = [0] * (total_exp + 1)
    for r in range(1, total_exp + 1):
        value = 1
        for e in exp:
            value *= comb(e + r - 1, r - 1)
        prod[r] = value
    total = 0
    for s in range(1, total_exp + 1):
        blocks = 0
        for t in range(s):
            r = s - t
            term = comb(s, t) * prod[r]
            blocks += -term if t % 2 else term
        total += blocks
    return total


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    # Deterministic for n < 2^64.
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


def exponent_pattern(n):
    factors = []

    def split(m):
        if m == 1:
            return
        if _is_prime(m):
            factors.append(m)
            return
        d = _pollard(m)
        split(d)
        split(m // d)

    split(n)
    factors.sort()
    exponents = []
    for p in factors:
        if exponents and exponents[-1][0] == p:
            exponents[-1][1] += 1
        else:
            exponents.append([p, 1])
    return tuple(sorted((e for _, e in exponents), reverse=True))


def solve():
    total = 0
    for pattern in patterns():
        g = chain_count(pattern)
        if g <= LIMIT and exponent_pattern(g) == pattern:
            total += g
    return total


if __name__ == "__main__":
    print(solve())
