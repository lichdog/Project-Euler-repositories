"""Problem 77: Find the first integer with over 5000 ways to be written as a sum of primes.
Approach: Sieve primes, then coin-change DP over prime parts for increasing targets.
Answer: 71
"""
def solve():
    limit = 200
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = b"\x00" * len(sieve[i*i::i])
    primes = [i for i in range(limit + 1) if sieve[i]]
    ways = [0] * (limit + 1)
    ways[0] = 1
    for p in primes:
        for total in range(p, limit + 1):
            ways[total] += ways[total - p]
    for n in range(2, limit + 1):
        if ways[n] > 5000:
            return n
    raise RuntimeError("limit too small")
if __name__ == "__main__":
    print(solve())
