"""Problem 425: Primes that are not relatives of 2, summed up to 10^7.
https://projecteuler.net/problem=425
Approach: Process primes in increasing order with a disjoint-set union
over the connection graph induced by primes up to the current one: add
edges from each prime to its smaller connected neighbours (one digit
changed to a smaller digit, or leading digit removed).  The prime is a
relative of 2 exactly when it lands in 2's component at that moment.
Edges are generated in bulk with NumPy.
"""
import numpy as np
from math import isqrt

def F(N):
    sieve = np.ones(N + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, isqrt(N) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.flatnonzero(sieve).astype(np.int64)
    prime_id = np.full(N + 1, -1, dtype=np.int32)
    prime_id[primes] = np.arange(primes.size, dtype=np.int32)
    edge_large = []
    edge_small = []
    # One digit changed to a smaller digit.
    place = 1
    while place <= N:
        digit = (primes // place) % 10
        for nd in range(10):
            mask = digit > nd
            if nd == 0:
                mask &= primes >= place * 10  # leading digit cannot vanish
            if not mask.any():
                continue
            idx = np.flatnonzero(mask)
            q = primes[idx] + (nd - digit[idx]) * place
            qid = prime_id[q]
            valid = qid >= 0
            edge_large.append(idx[valid].astype(np.int32))
            edge_small.append(qid[valid])
        place *= 10
    # Leading digit removed.
    length = 2
    while 10 ** (length - 1) <= N:
        lo = 10 ** (length - 1)
        hi = min(N, 10 ** length - 1)
        idx = np.flatnonzero((primes >= lo) & (primes <= hi))
        q = primes[idx] % lo
        valid = q >= 10 ** (length - 2)
        idx, q = idx[valid], q[valid]
        qid = prime_id[q]
        valid = qid >= 0
        edge_large.append(idx[valid].astype(np.int32))
        edge_small.append(qid[valid])
        length += 1
    large = np.concatenate(edge_large)
    small = np.concatenate(edge_small)
    order = np.argsort(large, kind='stable')
    large = large[order].tolist()
    small = small[order].tolist()
    parent = list(range(primes.size))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total = 0
    e = 0
    n_edges = len(large)
    for i, p in enumerate(primes.tolist()):
        while e < n_edges and large[e] == i:
            ra, rb = find(i), find(small[e])
            if ra != rb:
                parent[ra] = rb
            e += 1
        if find(i) != find(0):  # prime 2 has index 0
            total += p
    return total

def solve():
    return F(10 ** 7)

if __name__ == "__main__":
    print(solve())
