"""Problem 500: Smallest number with 2^500500 divisors, modulo 500500507.
https://projecteuler.net/problem=500
Approach: Each prime exponent plus one is a power of two; greedily apply the cheapest multiplier that doubles a divisor-count factor, using a heap over prime powers.
"""
import heapq


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, is_p in enumerate(sieve) if is_p]


def solve(steps=500500):
    # The 500500th prime is below 7.4 million; a generous bound is fine.
    primes = primes_upto(8_000_000)
    # Heap entries are multipliers: first p^1 (exponent 0 -> 1), then p^2
    # (exponent 1 -> 3), then p^4, p^8, ...; each step doubles (exponent+1).
    heap = [(p, p) for p in primes[:steps]]
    heapq.heapify(heap)
    answer = 1
    mod = 500500507
    for _ in range(steps):
        mult, p = heapq.heappop(heap)
        answer = answer * (mult % mod) % mod
        heapq.heappush(heap, (mult * mult, p))
    return answer


if __name__ == "__main__":
    print(solve())
