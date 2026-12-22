"""Add every positive integer that is not the sum of two abundant numbers.

Approach: Sieve proper-divisor sums to list abundant numbers, mark all pairwise sums up to the known bound, and add the unmarked.
Answer: 4179871
"""
def solve():
    limit = 28123
    proper = [0] * (limit + 1)
    for d in range(1, limit // 2 + 1):
        for multiple in range(2 * d, limit + 1, d):
            proper[multiple] += d
    abundant = [n for n in range(12, limit + 1) if proper[n] > n]
    expressible = bytearray(limit + 1)
    for i, a in enumerate(abundant):
        for b in abundant[i:]:
            if a + b > limit:
                break
            expressible[a + b] = 1
    return sum(n for n in range(1, limit + 1) if not expressible[n])


if __name__ == "__main__":
    print(solve())
