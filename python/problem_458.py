"""Problem 458: Last nine digits of the number of length-10^12 strings over a seven-letter alphabet with no seven consecutive distinct letters.
https://projecteuler.net/problem=458
Approach: Only the equality pattern of the last six letters matters.  There are 203 set partitions of six positions; building the transition matrix between restricted-growth encodings of these patterns and raising it to the required power modulo 10^9 (with 15-bit splitting so int64 matrix products cannot overflow) gives the count.
Answer: {ans}
"""
import numpy as np

MOD = 10 ** 9

def _patterns():
    pats = []
    def rec(cur, blocks):
        if len(cur) == 6:
            pats.append(tuple(cur))
            return
        for b in range(blocks + 1):
            cur.append(b)
            rec(cur, max(blocks, b + 1))
            cur.pop()
    rec([], 0)
    return pats

def _normalise(seq):
    mapping = {}
    out = []
    for v in seq:
        if v not in mapping:
            mapping[v] = len(mapping)
        out.append(mapping[v])
    return tuple(out)

def _matmul(a, b):
    a0 = a & 0x7FFF
    a1 = a >> 15
    b0 = b & 0x7FFF
    b1 = b >> 15
    r00 = (a0 @ b0) % MOD
    r01 = (a0 @ b1) % MOD
    r10 = (a1 @ b0) % MOD
    r11 = (a1 @ b1) % MOD
    return (r00 + (r01 + r10) * 32768 + r11 * ((1 << 30) % MOD)) % MOD

def solve(n=10 ** 12):
    if n <= 6:
        return 7 ** n
    pats = _patterns()
    index = {p: i for i, p in enumerate(pats)}
    size = len(pats)
    mat = np.zeros((size, size), dtype=np.int64)
    vec = np.zeros(size, dtype=np.int64)
    # Initial counts: P(7, d) assignments of actual letters to d blocks.
    for pat in pats:
        d = max(pat) + 1
        count = 1
        for v in range(7 - d + 1, 8):
            count *= v
        vec[index[pat]] = count % MOD
    for pat in pats:
        d = max(pat) + 1
        col = index[pat]
        for b in range(d):
            mat[index[_normalise(pat[1:] + (b,))], col] += 1
        if d < 6:
            mat[index[_normalise(pat[1:] + (d,))], col] += 7 - d
    exp = n - 6
    while exp:
        if exp & 1:
            # vec = mat @ vec, with splitting to avoid overflow.
            v0 = vec & 0x7FFF
            v1 = vec >> 15
            vec = ((mat @ v0) % MOD + ((mat @ v1) % MOD) * 32768) % MOD
        exp >>= 1
        if exp:
            mat = _matmul(mat, mat)
    return int(vec.sum() % MOD)

if __name__ == "__main__":
    print(solve())
