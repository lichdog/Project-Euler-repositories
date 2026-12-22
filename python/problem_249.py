"""Problem 249: Count subsets of the primes below 5000 whose sum is prime, modulo 10^16.
Approach: Knapsack dynamic programming over subset sums with NumPy, reducing modulo 10^16 every ten primes so 64-bit values cannot overflow; then add the counts at prime sums using Python integers.
Answer: 9275262564250418
"""
import numpy as np

def solve():
    limit = 5000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(limit) if sieve[i]]
    total = sum(primes)
    modulus = 10 ** 16
    dp = np.zeros(total + 1, dtype=np.uint64)
    dp[0] = 1
    current = 0
    for index, p in enumerate(primes):
        dp[p:current + p + 1] += dp[:current + 1].copy()
        current += p
        if index % 10 == 9:
            dp %= modulus
    dp %= modulus
    sum_sieve = bytearray(b"\x01") * (total + 1)
    sum_sieve[0:2] = b"\x00\x00"
    for i in range(2, int(total ** 0.5) + 1):
        if sum_sieve[i]:
            sum_sieve[i * i::i] = b"\x00" * len(sum_sieve[i * i::i])
    prime_sums = np.flatnonzero(np.frombuffer(sum_sieve, dtype=np.uint8))
    return sum(dp[prime_sums].tolist()) % modulus

if __name__ == "__main__":
    print(solve())
