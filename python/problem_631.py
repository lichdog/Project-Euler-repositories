"""Problem 631: Constrained permutations, f(10^18, 40).
https://projecteuler.net/problem=631
Approach: In a 1243-avoiding permutation, non-singleton direct-sum blocks
can occur only among the first two blocks: a later non-singleton block
would combine with an increasing pair before it, or with a 132 triple in
itself after a smaller element, to form 1243.  Hence, apart from identity
permutations, the shape is a non-singleton first block plus singleton
tail, a singleton then a 132-avoiding block plus tail, or a decreasing
first block then a 132-avoiding block plus tail.  Indecomposable blocks
with at most 40 inversions have length at most 41.  They are counted by
inserting a new minimum: for 1243-avoiding blocks the relevant parameters
are inversions, the longest 132-avoiding suffix, the longest increasing
suffix and the last block size, all of which update deterministically
with the insertion position; 132-avoiding blocks need only the increasing
suffix and last block size.  Summing the shapes with their tail choices
gives f(n, m) modulo 10^9+7.
"""
from collections import defaultdict

MOD = 1_000_000_007


def indecomposable_counts(nmax, m, avoid_132_only):
    """Counts by (length, inversions) of indecomposable blocks.

    If avoid_132_only is False, blocks are 1243-avoiding; otherwise they
    are 132-avoiding.  Blocks are built by inserting a new minimum at
    position pos into a permutation of length n (values shifted up by 1),
    which adds pos inversions.
    """
    counts = defaultdict(int)
    if nmax < 1:
        return counts
    # State: (inversions, t, e, r) where t = longest 132-avoiding suffix
    # (unused, kept equal to n, for 132-avoiding blocks), e = longest
    # increasing suffix, r = size of last direct-sum block.
    states = {(0, 1, 1, 1): 1}
    counts[(1, 0)] = 1
    for n in range(1, nmax):
        new_states = defaultdict(int)
        for (inv, t, e, r), cnt in states.items():
            # Insertion must not create the forbidden pattern: the suffix
            # after the new minimum must avoid 132 (for 1243-avoidance,
            # since the minimum could start a 1243), respectively be
            # increasing (for 132-avoidance, since the minimum plus a
            # decreasing pair would form 132).
            lo = max(0, n - e) if avoid_132_only else max(0, n - t)
            hi = min(n, m - inv)
            for pos in range(lo, hi + 1):
                if pos == n:
                    new_e = 1
                elif pos >= n - e:
                    new_e = (n - pos) + 1
                else:
                    new_e = e
                if avoid_132_only:
                    new_t = n + 1
                elif pos >= n - e:
                    # Suffix after the minimum is increasing, so a
                    # 132-avoiding suffix extends one place further.
                    new_t = t + 1
                else:
                    new_t = min(t, n - pos)
                new_r = r if pos <= n - r else n + 1
                key = (inv + pos, new_t, new_e, new_r)
                new_states[key] = (new_states[key] + cnt) % MOD
        states = new_states
        for (inv, t, e, r), cnt in states.items():
            if r == n + 1:
                counts[(n + 1, inv)] = (counts[(n + 1, inv)] + cnt) % MOD
    return counts


def f_value(n, m):
    total = (n + 1) % MOD  # identity permutations of lengths 0..n
    block_max = min(n, m + 1)
    blocks_1243 = indecomposable_counts(block_max, m, False)
    blocks_132 = indecomposable_counts(block_max, m, True)
    # One non-singleton first block, then a singleton tail.
    for (a, inv), cnt in blocks_1243.items():
        if a >= 2 and inv <= m and a <= n:
            total = (total + cnt * ((n - a + 1) % MOD)) % MOD
    # A singleton, then a 132-avoiding block, then a singleton tail.
    for (b, inv), cnt in blocks_132.items():
        if b >= 2 and inv <= m and b <= n - 1:
            total = (total + cnt * ((n - b) % MOD)) % MOD
    # A decreasing first block, then a 132-avoiding block, then a tail.
    for a in range(2, n + 1):
        inv_a = a * (a - 1) // 2
        if inv_a > m:
            break
        for (b, inv), cnt in blocks_132.items():
            if b >= 2 and inv_a + inv <= m and a + b <= n:
                total = (total + cnt * ((n - a - b + 1) % MOD)) % MOD
    return total


def solve():
    return f_value(10**18, 40)


if __name__ == "__main__":
    print(solve())
