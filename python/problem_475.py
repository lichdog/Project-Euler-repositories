"""Problem 475: Number of ways to rearrange 600 musicians from quartets into trios avoiding former quartet partners, modulo 10^9+7.
https://projecteuler.net/problem=475
Approach: Inclusion-exclusion over former-quartet pairs forced into a common trio.  Within one quartet, each subgraph of K4 contributes a signed monomial recording its numbers of singleton, pair and triple components; a knapsack convolution over the 3n quartets accumulates the total component counts, and each resulting component profile is weighted by the number of trio partitions extending it.
Answer: {ans}
"""
import math
import numpy as np
from itertools import combinations

MOD = 1000000007

def _quartet_terms():
    """Signed (s1, s2, coefficient) terms from subgraphs of one K4."""
    edges = list(combinations(range(4), 2))
    terms = {}
    for mask in range(1 << len(edges)):
        parent = list(range(4))
        def find(v):
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            return v
        chosen = 0
        for i, (a, b) in enumerate(edges):
            if mask >> i & 1:
                chosen += 1
                ra, rb = find(a), find(b)
                if ra != rb:
                    parent[ra] = rb
        sizes = {}
        for v in range(4):
            sizes[find(v)] = sizes.get(find(v), 0) + 1
        if max(sizes.values()) > 3:
            continue
        s1 = sum(1 for s in sizes.values() if s == 1)
        s2 = sum(1 for s in sizes.values() if s == 2)
        terms[(s1, s2)] = terms.get((s1, s2), 0) + (-1) ** chosen
    return [(s1, s2, c % MOD) for (s1, s2), c in terms.items() if c % MOD]

def solve(musicians=600):
    n = musicians // 12
    quartets = 3 * n
    terms = _quartet_terms()
    # dp[s1, s2]; s3 is determined by the number of musicians processed.
    dp = np.zeros((musicians + 1, musicians // 2 + 1), dtype=np.int64)
    dp[0, 0] = 1
    for _ in range(quartets):
        new = np.zeros_like(dp)
        for s1, s2, coeff in terms:
            shifted = np.zeros_like(dp)
            shifted[s1:, s2:] = dp[:musicians + 1 - s1, :musicians // 2 + 1 - s2]
            new = (new + coeff * shifted) % MOD
        dp = new
    factorials = [1] * (musicians + 1)
    for i in range(1, musicians + 1):
        factorials[i] = factorials[i - 1] * i % MOD
    inv6 = pow(6, MOD - 2, MOD)
    total = 0
    for s1 in range(musicians + 1):
        for s2 in range(musicians // 2 + 1):
            coeff = int(dp[s1, s2])
            if not coeff or s1 < s2 or (s1 - s2) % 3:
                continue
            triples = (s1 - s2) // 3
            weight = (factorials[s1] * pow(inv6, triples, MOD)
                      % MOD * pow(factorials[triples], MOD - 2, MOD) % MOD)
            total = (total + coeff * weight) % MOD
    return total

if __name__ == "__main__":
    print(solve())
