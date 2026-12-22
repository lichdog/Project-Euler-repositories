"""Problem 266: Find the pseudo square root of the product of primes below 190, modulo 10^16.
Approach: Meet in the middle over the 42 primes: enumerate subset products of
each half, sort both lists, and use a two-pointer scan for the largest
product not exceeding the square root.
Answer: 1096883702440585
"""
from math import isqrt, prod


def primes_below(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(limit) if sieve[i]]


def subset_products(primes):
    values = [1]
    for p in primes:
        values += [value * p for value in values]
    return values


def solve():
    primes = primes_below(190)
    limit = isqrt(prod(primes))
    left = sorted(subset_products(primes[:21]))
    right = sorted(subset_products(primes[21:]))
    best = 0
    j = len(right) - 1
    for a in left:
        while a * right[j] > limit:
            j -= 1
        best = max(best, a * right[j])
    return best % 10 ** 16


if __name__ == "__main__":
    print(solve())
