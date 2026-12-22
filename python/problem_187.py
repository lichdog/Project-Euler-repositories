"""Problem 187: Count semiprimes below 10^8.
Approach: Sieve the primes up to 5*10^7 (odd entries only), then for each prime p up to 10^4 count primes q with p <= q and p*q below 10^8 by binary search in the prime list.
Answer: 17427258
"""
from bisect import bisect_right

def solve():
    limit = 10 ** 8
    half = limit // 2
    sieve = bytearray(b"\x01") * ((half + 1) // 2)
    sieve[0] = 0
    i = 3
    while i * i <= half:
        if sieve[i // 2]:
            start = i * i // 2
            sieve[start::i] = b"\x00" * len(sieve[start::i])
        i += 2
    primes = [2] + [2 * i + 1 for i in range(1, len(sieve)) if sieve[i]]
    total = 0
    for p in primes:
        if p * p >= limit:
            break
        total += bisect_right(primes, (limit - 1) // p) - bisect_right(primes, p - 1)
    return total
if __name__ == "__main__":
    print(solve())
