"""Problem 324: Number of domino tilings of a 3x3x10^10000 tower modulo 100000007. https://projecteuler.net/problem=324
Approach: A profile transfer matrix over the 512 occupancy masks of a 3x3 layer generates the tiling counts; the even subsequence g(k)=f(2k) satisfies a linear recurrence of order 19 found by Berlekamp-Massey modulo the prime 100000007 and verified against further transfer-matrix terms, and the huge index is then evaluated by binary exponentiation of the companion matrix.
Answer: 96972774
"""
import numpy as np

MOD = 100000007

def _transitions():
    cells = [(r, c) for r in range(3) for c in range(3)]
    trans = []
    for mask in range(512):
        found = {}

        def rec(filled, next_mask):
            if filled == 0x1FF:
                found[next_mask] = found.get(next_mask, 0) + 1
                return
            i = next(i for i in range(9) if not filled >> i & 1)
            r, c = cells[i]
            rec(filled | 1 << i, next_mask | 1 << i)  # protrude to next layer
            for dr, dc in ((0, 1), (1, 0)):
                nr, nc = r + dr, c + dc
                if nr < 3 and nc < 3:
                    j = nr * 3 + nc
                    if not filled >> j & 1:
                        rec(filled | 1 << i | 1 << j, next_mask)

        rec(mask, 0)
        trans.append(list(found.items()))
    return trans

def _terms(count):
    """g(k) = f(2k) modulo MOD for k = 0..count-1, by transfer matrix."""
    trans = _transitions()
    matrix = np.zeros((512, 512), dtype=np.int64)
    for a, lst in enumerate(trans):
        for b, c in lst:
            matrix[a, b] = c
    vec = np.zeros(512, dtype=np.int64)
    vec[0] = 1
    out = []
    for n in range(2 * count):
        if n % 2 == 0:
            out.append(int(vec[0]))
        vec = (vec @ matrix) % MOD
    return out

def _berlekamp_massey(seq):
    """Recurrence coefficients rec with s[n] = sum_{i>=1} rec[i-1] s[n-i]."""
    connection = [1]
    previous = [1]
    length = 0
    shift = 1
    last_discrepancy = 1
    for n in range(len(seq)):
        discrepancy = sum(
            connection[i] * seq[n - i] for i in range(length + 1)
        ) % MOD
        if discrepancy == 0:
            shift += 1
            continue
        saved = connection[:]
        coef = discrepancy * pow(last_discrepancy, MOD - 2, MOD) % MOD
        if len(connection) < len(previous) + shift:
            connection += [0] * (len(previous) + shift - len(connection))
        for i in range(len(previous)):
            connection[i + shift] = (
                connection[i + shift] - coef * previous[i]
            ) % MOD
        if 2 * length <= n:
            length = n + 1 - length
            previous = saved
            last_discrepancy = discrepancy
            shift = 1
        else:
            shift += 1
    return [(-connection[i]) % MOD for i in range(1, length + 1)]

def solve():
    terms = _terms(600)
    rec = _berlekamp_massey(terms[:300])
    order = len(rec)
    # The transfer state has dimension 512, so a recurrence verified on
    # more than 512 consecutive terms holds for all subsequent terms.
    for n in range(order, len(terms)):
        assert terms[n] == sum(
            rec[i] * terms[n - 1 - i] for i in range(order)
        ) % MOD
    # Companion matrix exponentiation at k = 10^10000 / 2.
    companion = np.zeros((order, order), dtype=np.int64)
    companion[0] = rec
    for i in range(1, order):
        companion[i, i - 1] = 1
    vec = np.array(terms[:order][::-1], dtype=np.int64)  # g(order-1)..g(0)
    exponent = 5 * 10 ** 9999 - (order - 1)
    matrix = companion
    while exponent:
        if exponent & 1:
            vec = (matrix @ vec) % MOD
        exponent >>= 1
        if exponent:
            matrix = (matrix @ matrix) % MOD
    return int(vec[0])

if __name__ == "__main__":
    print(solve())
