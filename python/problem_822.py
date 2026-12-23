"""Project Euler 822: repeatedly squaring the smallest list entry.
https://projecteuler.net/problem=822

Approach: entries are b^(2^t); track them by log-value in a heap and
simulate until the smallest entry's square reaches the current maximum.
From then on the process is cyclic: every block of n-1 rounds squares
each entry exactly once in sorted order.  The remaining rounds are
divided into full cycles plus a remainder, and each final entry
b^(2^T) is evaluated modulo 1234567891 via Fermat reduction of the
exponent.

Answer: 950591530
"""
import heapq
import math

MOD = 1234567891


def solve(n=10**4, m=10**16):
    heap = [(math.log(b), b, 0) for b in range(2, n + 1)]
    heapq.heapify(heap)
    steps = 0
    while steps < m:
        logs = [x[0] for x in heap]
        if 2 * min(logs) >= max(logs):
            break
        log, b, t = heapq.heappop(heap)
        heapq.heappush(heap, (2 * log, b, t + 1))
        steps += 1
    entries = sorted(heap)
    q, r = divmod(m - steps, n - 1)
    total = 0
    for i, (log, b, t) in enumerate(entries):
        big_t = t + q + (1 if i < r else 0)
        total = (total + pow(b, pow(2, big_t, MOD - 1), MOD)) % MOD
    print(total)
    return total


if __name__ == "__main__":
    solve()
