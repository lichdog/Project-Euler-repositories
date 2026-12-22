"""Problem 419: Digit counts in the 10^12-th look-and-say term, modulo 2^30.
https://projecteuler.net/problem=419
Approach: The 40th term is split at points that persist under the
look-and-say map (the last digit on the left never equals the evolving
first digit on the right), giving 92 blocks.  Each block's image splits
into blocks again, and adjacent block pairs reachable under this
substitution always have differing boundary digits, so the substitution
exactly models the evolution; its transition matrix is exponentiated.
"""
from collections import Counter
from functools import lru_cache
import numpy as np

MOD = 1 << 30

def _las(s):
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(str(j - i))
        out.append(s[i])
        i = j
    return ''.join(out)

@lru_cache(maxsize=None)
def _first_digits(prefix, steps=25):
    res = []
    t = prefix
    for _ in range(steps):
        res.append(t[0])
        t = _las(t)[:60]
    return tuple(res)

def _split_blocks(s):
    splits = []
    for pos in range(1, len(s)):
        a = s[pos - 1]
        if s[pos] == a:
            continue
        if a not in _first_digits(s[pos:pos + 40]):
            splits.append(pos)
    blocks = []
    prev = 0
    for pos in splits + [len(s)]:
        blocks.append(s[prev:pos])
        prev = pos
    return blocks

def _segment(t, dictionary):
    """Segment t into dictionary blocks with differing boundary digits."""
    n = len(t)
    dp = [None] * (n + 1)
    dp[0] = []
    for i in range(n):
        if dp[i] is None:
            continue
        if i > 0 and t[i - 1] == t[i]:
            continue
        for b in dictionary:
            if t.startswith(b, i) and dp[i + len(b)] is None:
                dp[i + len(b)] = dp[i] + [b]
    return dp[n]

def _build_substitution():
    s = '1'
    for _ in range(39):
        s = _las(s)
    initial = _split_blocks(s)
    dictionary = set(initial)
    while True:
        bad = [b for b in sorted(dictionary)
               if _segment(_las(b), sorted(dictionary)) is None]
        if not bad:
            break
        for b in bad:
            dictionary.update(_split_blocks(_las(b)))
    blocks = sorted(dictionary)
    trans = {b: _segment(_las(b), blocks) for b in blocks}
    # Verify that every adjacent block pair reachable under substitution
    # has differing boundary digits, so blocks evolve independently.
    pairs = set(zip(initial, initial[1:]))
    for seg in trans.values():
        pairs.update(zip(seg, seg[1:]))
    changed = True
    while changed:
        changed = False
        new = set()
        for u, v in pairs:
            pair = (trans[u][-1], trans[v][0])
            if pair not in pairs:
                new.add(pair)
        if new:
            pairs.update(new)
            changed = True
    assert all(u[-1] != v[0] for u, v in pairs)
    return initial, blocks, trans

def _mat_mul(A, B):
    A0, A1 = A & 32767, A >> 15
    B0, B1 = B & 32767, B >> 15
    return ((A0 @ B0) % MOD
            + (((A0 @ B1 + A1 @ B0) % MOD) << 15) % MOD
            + (((A1 @ B1) % MOD) << 30) % MOD) % MOD

def _vec_mul(v, A):
    v0, v1 = v & 32767, v >> 15
    A0, A1 = A & 32767, A >> 15
    return ((v0 @ A0) % MOD
            + (((v0 @ A1 + v1 @ A0) % MOD) << 15) % MOD
            + (((v1 @ A1) % MOD) << 30) % MOD) % MOD

def solve(n=10 ** 12):
    initial, blocks, trans = _build_substitution()
    index = {b: i for i, b in enumerate(blocks)}
    size = len(blocks)
    mat = np.zeros((size, size), dtype=np.int64)
    for b, seg in trans.items():
        for piece in seg:
            mat[index[b], index[piece]] += 1
    counts = np.zeros(size, dtype=np.int64)
    for b, c in Counter(initial).items():
        counts[index[b]] = c
    steps = n - 40
    while steps:
        if steps & 1:
            counts = _vec_mul(counts, mat)
        steps >>= 1
        if steps:
            mat = _mat_mul(mat, mat)
    digit_counts = np.array([[b.count('1'), b.count('2'), b.count('3')]
                             for b in blocks], dtype=np.int64)
    result = counts @ digit_counts % MOD
    return ','.join(str(int(x)) for x in result)

if __name__ == "__main__":
    print(solve())
