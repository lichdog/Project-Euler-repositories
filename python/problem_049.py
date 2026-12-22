"""Problem 49: Find the other four-digit prime arithmetic sequence whose terms are digit permutations of each other.
Approach: Group four-digit primes by sorted digits and look for three-term arithmetic progressions.
Answer: 296962999629
"""
from collections import defaultdict
from math import isqrt

def solve():
    limit = 10000
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i*i:limit:i] = b"\x00" * ((limit - 1 - i*i) // i + 1)
    groups = defaultdict(list)
    for n in range(1000, 10000):
        if sieve[n]:
            groups["".join(sorted(str(n)))].append(n)
    for group in groups.values():
        members = set(group)
        for a in group:
            for b in group:
                if b <= a:
                    continue
                c = 2 * b - a
                if c in members and a != 1487:
                    return int(f"{a}{b}{c}")
    return 0

if __name__ == "__main__":
    print(solve())
