"""Problem 87: Count numbers below fifty million expressible as prime square plus cube plus fourth power.
Approach: Sieve primes to 7071 and collect all bounded sums in a set.
Answer: 1097343
"""
def solve():
    limit = 50_000_000
    bound = int(limit ** 0.5) + 1
    sieve = bytearray(b"\x01") * (bound + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(bound ** 0.5) + 1):
        if sieve[i]:
            sieve[i*i::i] = b"\x00" * len(sieve[i*i::i])
    primes = [i for i in range(bound + 1) if sieve[i]]
    squares = [p * p for p in primes]
    cubes = [p ** 3 for p in primes if p ** 3 < limit]
    fourths = [p ** 4 for p in primes if p ** 4 < limit]
    seen = set()
    for fourth in fourths:
        for cube in cubes:
            partial = fourth + cube
            if partial >= limit:
                break
            for square in squares:
                if partial + square >= limit:
                    break
                seen.add(partial + square)
    return len(seen)
if __name__ == "__main__":
    print(solve())
