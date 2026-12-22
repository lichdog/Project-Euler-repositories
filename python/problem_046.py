"""Problem 46: Find the smallest odd composite that is not a prime plus twice a square.
Approach: Sieve primes, then for each odd composite test whether subtracting twice a square leaves a prime.
Answer: 5777
"""
from math import isqrt

def solve():
    limit = 100000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i*i:limit:i] = b"\x00" * ((limit - 1 - i*i) // i + 1)
    n = 9
    while True:
        if not sieve[n]:
            ok = False
            s = 1
            while 2 * s * s < n:
                if sieve[n - 2 * s * s]:
                    ok = True
                    break
                s += 1
            if not ok:
                return n
        n += 2

if __name__ == "__main__":
    print(solve())
