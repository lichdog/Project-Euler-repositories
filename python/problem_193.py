"""Problem 193: Count squarefree numbers below 2^50.
Approach: Use the Mobius summatory identity sum_i mu(i) * floor(2^50 / i^2). Compute mu up to 2^25 with numpy: divide out prime factors up to 2^12.5, zero out multiples of prime squares, and note any remaining factor above 1 must be a single prime.
Answer: 684465067343069
"""
import numpy as np

def solve():
    x = 1 << 50
    n = 1 << 25
    lim = int(n ** 0.5) + 1
    sieve = bytearray(b"\x01") * (lim + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(lim ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(lim + 1) if sieve[i]]
    rem = np.arange(n + 1, dtype=np.int32)
    mu = np.ones(n + 1, dtype=np.int8)
    mu[0] = 0
    for p in primes:
        rem[p::p] //= p
        mu[p::p] *= -1
        mu[p * p::p * p] = 0
    mu[rem > 1] *= -1
    total = 0
    step = 1 << 22
    for start in range(1, n + 1, step):
        i = np.arange(start, min(n + 1, start + step), dtype=np.int64)
        total += int(np.dot(mu[start:start + len(i)].astype(np.int64), x // (i * i)))
    return total
if __name__ == "__main__":
    print(solve())
