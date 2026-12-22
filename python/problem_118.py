"""Problem 118: Count the sets of primes that between them use each digit from one to nine exactly once.
Approach: Count primes for every digit mask by permuting its digits, then DP over masks, always covering the lowest set bit next.
Answer: 44680
"""
import itertools
from collections import defaultdict


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def solve():
    prime_count = defaultdict(int)
    for mask in range(1, 512):
        digits = [d for d in range(1, 10) if mask >> (d - 1) & 1]
        if len(digits) > 1 and sum(digits) % 3 == 0:
            continue
        for perm in itertools.permutations(digits):
            if len(digits) > 1 and perm[-1] not in (1, 3, 7, 9):
                continue
            number = 0
            for d in perm:
                number = number * 10 + d
            if is_prime(number):
                prime_count[mask] += 1
    ways = [0] * 512
    ways[0] = 1
    for mask in range(1, 512):
        lowest = mask & -mask
        submask = mask
        while submask:
            if submask & lowest and prime_count[submask]:
                ways[mask] += prime_count[submask] * ways[mask ^ submask]
            submask = (submask - 1) & mask
    return ways[511]


if __name__ == "__main__":
    print(solve())
