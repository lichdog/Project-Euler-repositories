"""Problem 50: Find the prime below one million expressible as the sum of the most consecutive primes.
Approach: Sieve primes, use prefix sums, and track the longest run whose sum stays below a million and is prime.
Answer: 997651
"""
from math import isqrt

def solve():
    limit = 1_000_000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i*i:limit:i] = b"\x00" * ((limit - 1 - i*i) // i + 1)
    primes = [i for i in range(2, limit) if sieve[i]]
    prefix = [0]
    for p in primes:
        prefix.append(prefix[-1] + p)
    best_len, best_prime = 0, 0
    for start in range(len(primes)):
        # Even the shortest run beating the record must fit below the limit.
        if start + best_len + 1 >= len(prefix):
            break
        if prefix[start + best_len + 1] - prefix[start] >= limit:
            break
        end = start + best_len + 1
        while end < len(prefix) and prefix[end] - prefix[start] < limit:
            total = prefix[end] - prefix[start]
            if sieve[total]:
                best_len = end - start
                best_prime = total
            end += 1
    return best_prime

if __name__ == "__main__":
    print(solve())
