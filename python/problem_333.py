"""Problem 333: Sum of primes below one million with exactly one special partition.
https://projecteuler.net/problem=333
Approach: Dynamic programming over powers of two, where the state is the largest allowed power-of-three exponent, enforcing antichain partitions into 2^i*3^j terms.
"""
import numpy as np


def partition_counts(limit):
    # dp[bound, s] = ways using processed powers of two, with next
    # power-of-three exponent required to be < bound, summing to s.
    dp = np.zeros((14, limit), dtype=np.int64)
    dp[13, 0] = 1
    for i in range(20):
        if (1 << i) >= limit and i > 0:
            # Larger i only give larger terms, but i=0 term 1 is needed
            # when limit is small; the loop below skips terms >= limit.
            pass
        suffix = np.zeros_like(dp)
        # suffix[j] = sum_{bound>j} dp[bound]
        suffix[:13] = np.cumsum(dp[13:0:-1], axis=0)[::-1]
        newdp = dp.copy()
        for j in range(13):
            value = (1 << i) * (3**j)
            if value < limit:
                newdp[j, value:] += suffix[j, :limit - value]
        dp = newdp
    return np.sum(dp, axis=0)


def solve():
    limit = 1_000_000
    counts = partition_counts(limit)
    is_prime = bytearray(b"\x01") * limit
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, int(limit**0.5) + 1):
        if is_prime[p]:
            is_prime[p * p:limit:p] = b"\x00" * (((limit - 1 - p * p) // p) + 1)
    return sum(q for q in range(limit) if is_prime[q] and counts[q] == 1)


if __name__ == "__main__":
    print(solve())
