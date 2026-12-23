"""Problem 616: Sum of creative integers up to 10^12, where n is creative
if starting from the list {n} one can reach a list containing any
prescribed m > 1 by splitting a^b into a, b or combining a, b into a^b.
https://projecteuler.net/problem=616
Approach: Write n = c^d with c not a perfect power.  If d = 1, n cannot
move.  If c and d are both prime, the only reachable lists are {c^d},
{c, d} and {d^c}; and {16} only reaches lists of 2s and 4s.  In every
other case a short case analysis on c and d (splitting n as c^d or as
(c^(d/p))^p, and splitting c or d when they are composite) reaches a
list containing either 2 and 2^K with K >= 3, or 2 together with two
further elements, one of them odd.  The latter gives the former: with
an even third element z and odd x, (2^x)^z is a power of two with even
exponent and splits as a square; with two odd elements x, y, going
through {2, x^y}, {2, x^(y-1), x} and {2^x, x, y-1} likewise produces
2 and a large power of two.  From {2, 2^K}, K >= 3, combining and
splitting as a square replaces K by 2^(K-1), so K can be made at
least any prescribed m; then 2^(2^K) splits with exponent 2^m,
revealing 2^m, which splits to reveal m.  Hence the creative integers
are exactly the perfect powers other than p^q with p, q prime and 16,
and both sets are enumerated directly.
"""
import math


def creative_sum(limit):
    perfect_powers = set()
    exponent = 2
    while 2**exponent <= limit:
        base = 2
        while base**exponent <= limit:
            perfect_powers.add(base**exponent)
            base += 1
        exponent += 1

    # Excluded: p^q with p and q both prime, and 16.
    root = math.isqrt(limit)
    sieve = bytearray(b"\x01") * (root + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(root) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((root - i * i) // i + 1)
    excluded = {16} if limit >= 16 else set()
    for p in range(2, root + 1):
        if not sieve[p]:
            continue
        value = p * p
        exponent = 2
        while value <= limit:
            if sieve[exponent]:
                excluded.add(value)
            if value > limit // p:
                break
            value *= p
            exponent += 1
    return sum(perfect_powers) - sum(excluded)


def solve():
    return creative_sum(10**12)


if __name__ == "__main__":
    print(solve())
