"""Problem 274: Sum divisibility multipliers for primes below 10^7 coprime to 10.
Approach: The multiplier for p must satisfy 10*m=1 modulo p, so it is the
modular inverse of 10 modulo p; sieve the primes and sum the inverses.
Answer: 1601912348822
"""
from math import isqrt


def solve():
    limit = 10 ** 7
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return sum(pow(10, -1, p) for p in range(3, limit) if sieve[p] and p != 5)


if __name__ == "__main__":
    print(solve())
