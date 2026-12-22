"""Add all amicable numbers below 10000.

Approach: Sieve proper-divisor sums for the whole range, then keep mutual pairs.
Answer: 31626
"""
def solve():
    limit = 10000
    proper = [0] * limit
    for d in range(1, limit // 2 + 1):
        for multiple in range(2 * d, limit, d):
            proper[multiple] += d
    return sum(n for n in range(2, limit)
               if proper[n] < limit and proper[n] != n and proper[proper[n]] == n)


if __name__ == "__main__":
    print(solve())
