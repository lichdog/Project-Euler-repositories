"""Smallest prime in an eight-prime digit-replacement family.

Approach: sieve primes, then for each prime in increasing order try every
mask of equal digits to replace and count the primes obtained.
Answer: 121313
"""
from itertools import combinations


def solve():
    limit = 1_000_000
    is_prime = bytearray(b"\x01") * limit
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i:limit:i] = b"\x00" * ((limit - 1 - i * i) // i + 1)
    for p in range(2, limit):
        if not is_prime[p]:
            continue
        s = str(p)
        for size in range(1, len(s)):
            for positions in combinations(range(len(s)), size):
                if len({s[i] for i in positions}) != 1:
                    continue
                count = 0
                for d in "0123456789":
                    if positions[0] == 0 and d == "0":
                        continue
                    t = list(s)
                    for i in positions:
                        t[i] = d
                    if is_prime[int("".join(t))]:
                        count += 1
                if count >= 8:
                    return p
    raise RuntimeError("not found")


if __name__ == "__main__":
    print(solve())
