"""Problem 936: Count unlabelled peerless trees (no edge joining equal degrees) up to 50 vertices.
Approach: Count parent-rooted trees by root degree and size.  Children of a degree-d root form a
multiset of parent-rooted trees whose root degree differs from d; the multiset generating
function is updated one child size at a time.  Otter's dissimilarity relation, with edge-rooted
trees restricted to unequal endpoint degrees, converts node-rooted counts to unrooted counts.
Answer: 12144907797522336
Link: https://projecteuler.net/problem=936
"""
import numpy as np
from math import comb


def peerless_counts(N):
    # R[d][s]: parent-rooted trees of size s whose root has total degree d
    # (the parent edge counts towards d, so the root has d-1 children).
    R = [[0] * (N + 1) for _ in range(N + 2)]
    # f[d][size, k]: multisets of child subtrees for a degree-d parent,
    # with total size `size` and k children, using child sizes processed so far.
    f = [np.zeros((N, N + 1), dtype=object) for _ in range(N + 1)]
    for d in range(N + 1):
        f[d][0, 0] = 1
    for s in range(1, N + 1):
        for d in range(1, N + 1):
            if s == 1:
                R[d][s] = 1 if d == 1 else 0
            elif d - 1 <= s - 1:
                R[d][s] = f[d][s - 1, d - 1]
        total_R = sum(R[e][s] for e in range(1, N + 1))
        if s < N:
            # Adjoin child subtrees of size s: for parent degree d there are
            # total_R - R[d][s] admissible child types of this size.
            t = s
            for d in range(N + 1):
                a = total_R - (R[d][s] if d >= 1 else 0)
                if a == 0:
                    continue
                old = f[d].copy()
                for m in range(1, (N - 1) // t + 1):
                    coeff = comb(a + m - 1, m)
                    f[d][m * t:, m:] += coeff * old[:N - m * t, :N + 1 - m]
    P = [0] * (N + 1)
    for n in range(1, N + 1):
        if n == 1:
            node_rooted = 1
        else:
            node_rooted = sum(f[d][n - 1, d] for d in range(N + 1) if d <= n - 1)
        # Unordered edge-rooted trees: two parent-rooted halves whose root
        # degrees differ.  Summing over d<e counts each unordered pair once.
        edge_rooted = 0
        for d in range(1, N + 1):
            Rd = R[d]
            for e in range(d + 1, N + 1):
                Re = R[e]
                edge_rooted += sum(Rd[s] * Re[n - s] for s in range(1, n))
        P[n] = node_rooted - edge_rooted
    return P


def solve():
    P = peerless_counts(50)
    return sum(P[3:51])


if __name__ == "__main__":
    print(solve())
