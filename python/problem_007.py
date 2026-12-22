"""Find the 10001st prime number.

Approach: Sieve up to a proven upper bound for the nth prime, then pick the nth survivor.
Answer: 104743
"""
from math import log

def solve():
    n = 10001
    bound = int(n * (log(n) + log(log(n)))) + 10
    sieve = bytearray(b"\x01") * (bound + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, int(bound ** 0.5) + 1):
        if sieve[p]:
            sieve[p*p::p] = b"\x00" * len(sieve[p*p::p])
    primes = [i for i, is_p in enumerate(sieve) if is_p]
    return primes[n - 1]


if __name__ == "__main__":
    print(solve())
