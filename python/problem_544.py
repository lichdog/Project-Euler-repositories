"""Problem 544: Sum over n of the number of proper colourings of a 9x10 grid with n colours, modulo 1,000,000,007.
https://projecteuler.net/problem=544
Approach: Count partitions of the cells into k independent sets by plug DP over the frontier partition of one row (width 9); a colouring count is then sum_k a_k * n*(n-1)*...*(n-k+1).  Transitions for each column are precomputed once and applied to the state-by-k DP matrix with NumPy segment sums.  Joining a colour class that has left the frontier contributes a factor k minus the number of frontier classes.
"""
from collections import defaultdict

import numpy as np

MOD = 1_000_000_007


def _canonical(state):
    mapping = {}
    out = []
    for x in state:
        if x not in mapping:
            mapping[x] = len(mapping)
        out.append(mapping[x])
    return tuple(out)


def _states_for(width, c):
    """Frontier partitions before placing column c of a row.

    Adjacent frontier cells must differ, except the pair (c-1, c), which are
    diagonal neighbours across two rows and may share a colour class.
    """
    states = {()}
    for i in range(width):
        new = set()
        for s in states:
            blocks = set(s)
            for b in blocks:
                if i > 0 and b == s[-1] and i != c:
                    continue
                new.add(s + (b,))
            new.add(s + (len(blocks),))
        states = new
    return sorted(states)


def _build_ops(width):
    state_lists = [_states_for(width, c) for c in range(width)]
    ops = []
    for c in range(width):
        src_list = state_lists[c]
        dst_list = state_lists[c + 1] if c + 1 < width else state_lists[0]
        dst_index = {s: i for i, s in enumerate(dst_list)}
        join_src, join_dst = [], []
        new_src, new_dst, new_blocks = [], [], []
        for si, state in enumerate(src_list):
            blocks = set(state)
            forbidden = {state[c]}
            if c > 0:
                forbidden.add(state[c - 1])
            for b in blocks - forbidden:
                ns = list(state)
                ns[c] = b
                join_src.append(si)
                join_dst.append(dst_index[_canonical(ns)])
            ns = list(state)
            ns[c] = max(blocks) + 1
            new_src.append(si)
            new_dst.append(dst_index[_canonical(ns)])
            new_blocks.append(len(blocks))

        def prep(src, dst):
            src = np.array(src, dtype=np.int64)
            dst = np.array(dst, dtype=np.int64)
            order = np.argsort(dst, kind="stable")
            src, dst = src[order], dst[order]
            counts = np.bincount(dst, minlength=len(dst_list))
            starts = np.zeros(len(dst_list), dtype=np.int64)
            starts[1:] = np.cumsum(counts)[:-1]
            return src, counts, starts, order

        join = prep(join_src, join_dst)[:3]
        new_src_arr, new_counts, new_starts, order = prep(new_src, new_dst)
        blocks_arr = np.array(new_blocks, dtype=np.int64)[order]
        ops.append((join, (new_src_arr, new_counts, new_starts), blocks_arr, len(dst_list)))
    return state_lists, ops


def _segment_sum(contrib, counts, starts):
    contrib = np.vstack([contrib, np.zeros((1, contrib.shape[1]), dtype=np.int64)])
    summed = np.add.reduceat(contrib, starts, axis=0)
    summed[counts == 0] = 0
    return summed


def _apply_op(dp, op):
    (join_src, join_counts, join_starts), (new_src, new_counts, new_starts), blocks, _ = op
    result = _segment_sum(dp[join_src], join_counts, join_starts)
    base = dp[new_src]
    k_values = np.arange(dp.shape[1], dtype=np.int64)
    closed = base * (k_values[None, :] - blocks[:, None])
    shifted = np.zeros_like(base)
    shifted[:, 1:] = base[:, :-1]
    result = result + _segment_sum(closed + shifted, new_counts, new_starts)
    return result % MOD


def partition_counts(rows, cols):
    """a_k = number of partitions of the grid into k independent sets."""
    if cols > rows:
        rows, cols = cols, rows
    state_lists, ops = _build_ops(cols)
    # First row by direct dictionary DP over the processed prefix.
    dp_dict = {((), 0): 1}
    for c in range(cols):
        ndp = defaultdict(int)
        for (state, k), count in dp_dict.items():
            blocks = set(state)
            forbidden = {state[c - 1]} if c > 0 else set()
            for b in blocks - forbidden:
                ns = _canonical(state + (b,))
                ndp[(ns, k)] = (ndp[(ns, k)] + count) % MOD
            ns = _canonical(state + (len(blocks),))
            closed = k - len(blocks)
            if closed > 0:
                ndp[(ns, k)] = (ndp[(ns, k)] + count * closed) % MOD
            ndp[(ns, k + 1)] = (ndp[(ns, k + 1)] + count) % MOD
        dp_dict = ndp
    dp = np.zeros((len(state_lists[0]), rows * cols + 1), dtype=np.int64)
    index = {s: i for i, s in enumerate(state_lists[0])}
    for (state, k), count in dp_dict.items():
        dp[index[state], k] = count
    for _ in range(1, rows):
        for c in range(cols):
            dp = _apply_op(dp, ops[c])
    return dp.sum(axis=0) % MOD


def F(rows, cols, n):
    total = 0
    for k, a in enumerate(partition_counts(rows, cols)):
        falling = 1
        for i in range(k):
            falling = falling * (n - i) % MOD
        total = (total + int(a) * falling) % MOD
    return total


def S(rows, cols):
    counts = partition_counts(rows, cols)
    total = 0
    for n in range(1, rows * cols + 1):
        for k, a in enumerate(counts):
            falling = 1
            for i in range(k):
                falling = falling * (n - i) % MOD
            total = (total + int(a) * falling) % MOD
    return total


def solve():
    return S(9, 10)


if __name__ == "__main__":
    print(solve())
