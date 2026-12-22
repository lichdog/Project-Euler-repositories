"""Problem 263: Sum the first four engineers' paradises.
Approach: A segmented odd-only sieve finds blocks where n-9, n-3, n+3 and n+9
are prime with no primes between consecutive ones; the five nearby numbers
are then tested for practicality via their prime factorisations.
Answer: 2039506520
"""
from math import isqrt

import numpy as np


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(limit + 1) if sieve[i]]


PRIMES = primes_upto(100000)


def is_practical(n):
    if n == 1:
        return True
    x = n
    sigma = 1
    for p in PRIMES:
        if p * p > x:
            break
        if x % p == 0:
            if p > sigma + 1:
                return False
            exponent = 0
            while x % p == 0:
                x //= p
                exponent += 1
            sigma *= (p ** (exponent + 1) - 1) // (p - 1)
    return x == 1 or x <= sigma + 1


def solve():
    found = []
    block = 10_000_000
    low = 0
    while len(found) < 4:
        high = low + block
        size = (high + 20 - low) // 2 + 1
        sieve = bytearray(b"\x01") * size
        for p in PRIMES:
            if p == 2:
                continue
            if p * p > high + 20:
                break
            start = max(p * p, ((low + p - 1) // p) * p)
            if start % 2 == 0:
                start += p
            if start > high + 20:
                continue
            index = (start - low) // 2
            sieve[index::p] = b"\x00" * (((size - 1 - index) // p) + 1)
        if low == 0:
            sieve[0] = 0
        array = np.frombuffer(sieve, dtype=np.uint8)
        m = len(array) - 9
        mask = (array[:m] & array[3:m + 3] & array[6:m + 6] & array[9:m + 9]
                & ~array[1:m + 1] & ~array[2:m + 2] & ~array[4:m + 4]
                & ~array[5:m + 5] & ~array[7:m + 7] & ~array[8:m + 8]) > 0
        for index in np.flatnonzero(mask):
            n = low + 2 * int(index) + 1 + 9
            if all(is_practical(n + d) for d in (-8, -4, 0, 4, 8)):
                found.append(n)
                if len(found) == 4:
                    break
        low = high
    return sum(found)


if __name__ == "__main__":
    print(solve())
