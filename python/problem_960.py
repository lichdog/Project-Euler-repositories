"""Problem 960: Total score over all successful stone-removal sequences, n=100.
Approach: A successful sequence has n-1 turns; view turns as edges on the n
labelled piles. Weighted degrees are all n-1 and edge weights sum to n, so
each component with s vertices and e edges satisfies s(n-1)=en, forcing one
component: the graph is a tree. Cutting an edge that separates k and n-k
vertices forces the two removal amounts to be n-k and k (sum the weighted
degrees on each side), contributing min(k,n-k). Summing over labelled trees
(Cayley counts k^(k-2)) and over the (n-1)! turn orders gives the formula
evaluated below modulo 1,000,000,007.
Answer: 243559751
Link: https://projecteuler.net/problem=960
"""
from math import comb, factorial

MOD = 1_000_000_007


def _trees(k):
    return 1 if k == 1 else k ** (k - 2)


def F(n, mod=None):
    total = 0
    for k in range(1, n):
        total += (comb(n, k) * k * (n - k) * _trees(k) * _trees(n - k)
                  * min(k, n - k))
    total = total // 2 * factorial(n - 1)
    return total % mod if mod else total


def solve():
    return F(100, MOD)


if __name__ == "__main__":
    print(solve())
