"""Problem 619: Number of nonempty subsets of {1000000, ..., 1234567}
whose product is a perfect square, modulo 10^9+7.
https://projecteuler.net/problem=619
Approach: Each integer gives a vector over GF(2) of primes occurring to an
odd power; square-product subsets are the kernel of this matrix, so the
count is 2^(rows - rank) - 1. Rows containing a prime that occurs in no
other remaining row are independent and can be peeled off repeatedly
without changing the nullity. The remaining core is sparse, and its rank
is found by exact Gaussian elimination always pivoting on a column of
minimum degree (with the lightest available pivot row), which keeps
fill-in tiny.
"""
import collections
import heapq
from collections import deque

MOD = 1_000_000_007


def _parity_rows(a, b):
    sieve = bytearray(b"\x01") * (b + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(b**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((b - i * i) // i + 1)
    primes = [i for i in range(2, b + 1) if sieve[i]]
    numbers = list(range(a, b + 1))
    rows = [[] for _ in range(b - a + 1)]
    for p in primes:
        start = ((a + p - 1) // p) * p
        for multiple in range(start, b + 1, p):
            idx = multiple - a
            odd = 0
            while numbers[idx] % p == 0:
                numbers[idx] //= p
                odd ^= 1
            if odd:
                rows[idx].append(p)
    return rows


def _core(rows):
    count = collections.Counter(p for row in rows for p in row)
    prime_rows = collections.defaultdict(list)
    for i, row in enumerate(rows):
        for p in row:
            prime_rows[p].append(i)
    alive = [True] * len(rows)
    queue = deque(p for p, c in count.items() if c == 1)
    while queue:
        p = queue.popleft()
        if count[p] != 1:
            continue
        for i in prime_rows[p]:
            if alive[i]:
                alive[i] = False
                for q in rows[i]:
                    count[q] -= 1
                    if count[q] == 1:
                        queue.append(q)
                break
    core = [rows[i] for i in range(len(rows)) if alive[i]]
    peeled = len(rows) - len(core)
    primes = sorted({p for row in core for p in row})
    column = {p: i for i, p in enumerate(primes)}
    core = [[column[p] for p in row] for row in core]
    return core, len(primes), peeled


def _rank(rows, ncols):
    rows = [set(row) for row in rows]
    col_rows = [set() for _ in range(ncols)]
    for i, row in enumerate(rows):
        for c in row:
            col_rows[c].add(i)
    heap = [(len(col_rows[c]), c) for c in range(ncols) if col_rows[c]]
    heapq.heapify(heap)
    active_col = [True] * ncols
    rank = 0
    while heap:
        degree, c = heapq.heappop(heap)
        if not active_col[c] or degree != len(col_rows[c]) or degree == 0:
            continue
        pivot = min(col_rows[c], key=lambda r: len(rows[r]))
        rank += 1
        pivot_set = rows[pivot]
        others = list(col_rows[c] - {pivot})
        active_col[c] = False
        for cc in pivot_set:
            col_rows[cc].discard(pivot)
            if active_col[cc] and col_rows[cc]:
                heapq.heappush(heap, (len(col_rows[cc]), cc))
        rows[pivot] = set()
        for r in others:
            old = rows[r]
            new = old ^ pivot_set
            for cc in old - new:
                col_rows[cc].discard(r)
                if active_col[cc] and col_rows[cc]:
                    heapq.heappush(heap, (len(col_rows[cc]), cc))
            for cc in new - old:
                col_rows[cc].add(r)
                if active_col[cc]:
                    heapq.heappush(heap, (len(col_rows[cc]), cc))
            rows[r] = new
    return rank


def square_subsets(a, b):
    rows = _parity_rows(a, b)
    core, ncols, peeled = _core(rows)
    rank = peeled + _rank(core, ncols)
    nullity = len(rows) - rank
    return (pow(2, nullity, MOD) - 1) % MOD


def solve():
    return square_subsets(1_000_000, 1_234_567)


if __name__ == "__main__":
    print(solve())
