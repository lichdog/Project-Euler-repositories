"""Problem 37: Sum the eleven primes that stay prime when digits are truncated from either side.
Approach: Sieve up to two million, scan upward, and test all left and right truncations until eleven are found.
Answer: 748317
"""
from math import isqrt

def solve():
    limit = 2_000_000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i*i:limit:i] = b"\x00" * ((limit - 1 - i*i) // i + 1)
    found = []
    n = 11
    while len(found) < 11:
        if sieve[n]:
            s = str(n)
            if all(sieve[int(s[i:])] and sieve[int(s[:len(s)-i])] for i in range(1, len(s))):
                found.append(n)
        n += 1
    return sum(found)

if __name__ == "__main__":
    print(solve())
