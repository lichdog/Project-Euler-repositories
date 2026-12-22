"""Problem 303: Sum of f(n)/n for n <= 10000, where f(n) is the least multiple of n using only digits 0, 1, 2. https://projecteuler.net/problem=303
Approach: For each n, breadth-first search over remainders modulo n, appending digits 0, 1, 2 in order, gives the least such multiple; parent pointers reconstruct it.  The values of n are split over worker processes.
Answer: 1111981904675169
"""
import os
from multiprocessing import Pool

def _quotient(n):
    if n <= 2:
        return 1
    parent = [-1] * n
    digit = bytearray(n)
    queue = [1, 2]
    parent[1] = -2
    digit[1] = 1
    parent[2] = -2
    digit[2] = 2
    head = 0
    while head < len(queue):
        r = queue[head]
        head += 1
        nr = (r * 10) % n
        for d in (0, 1, 2):
            if parent[nr] == -1:
                parent[nr] = r
                digit[nr] = d
                if nr == 0:
                    head = len(queue)
                    break
                queue.append(nr)
            nr += 1
            if nr == n:
                nr = 0
    chars = []
    cur = 0
    while cur != -2:
        chars.append(chr(48 + digit[cur]))
        cur = parent[cur]
    return int("".join(reversed(chars))) // n

def _sum_chunk(ns):
    return sum(_quotient(n) for n in ns)

def solve(limit=10000):
    workers = min(4, os.cpu_count() or 1)
    if workers == 1:
        return _sum_chunk(range(1, limit + 1))
    # Largest n first, greedily balanced over chunks (work grows with n).
    chunks = [[] for _ in range(workers * 8)]
    weights = [0] * len(chunks)
    for n in range(limit, 0, -1):
        i = min(range(len(chunks)), key=lambda j: weights[j])
        chunks[i].append(n)
        weights[i] += n
    with Pool(workers) as pool:
        return sum(pool.map(_sum_chunk, chunks))

if __name__ == "__main__":
    print(solve())
