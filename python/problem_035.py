"""Problem 35: Count circular primes below one million.
Approach: Sieve primes, then keep those whose every digit rotation is also prime.
Answer: 55
"""
from math import isqrt

def solve():
    limit = 1_000_000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i*i:limit:i] = b"\x00" * ((limit - 1 - i*i) // i + 1)
    count = 0
    for n in range(2, limit):
        if not sieve[n]:
            continue
        s = str(n)
        if all(sieve[int(s[i:] + s[:i])] for i in range(len(s))):
            count += 1
    return count

if __name__ == "__main__":
    print(solve())
