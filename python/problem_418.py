"""Problem 418: Factorisation triple of 43! minimising c/a.
https://projecteuler.net/problem=418
Approach: Split the prime exponents of 43! into two halves with about
28M and 24M assignments of exponents to the three factors.  An assignment
is summarised by (log a-log b, log a-log c); pairs from the two halves
with both coordinates within 0.002 in absolute value are enumerated by
grid hashing, which must contain the optimum since a triple with
log(c/a) below 0.002 is found.  The best pair is decoded exactly.
"""
import math
import os
from multiprocessing import Pool
import numpy as np

_UA = _VA = _UB = _VB = None
_UNIQ = _STARTS = _ENDS = _ORDER = None
_D = 0.002

def _options(e):
    return [(i, j) for i in range(e + 1) for j in range(e + 1 - i)]

def _generate(prime_exponents):
    u = np.zeros(1)
    v = np.zeros(1)
    for p, e in prime_exponents:
        opts = _options(e)
        logp = math.log(p)
        du = np.array([(i - j) * logp for i, j in opts])
        dv = np.array([(2 * i + j - e) * logp for i, j in opts])
        old = u.size
        u = np.repeat(u, len(opts))
        u += np.tile(du, old)
        v = np.repeat(v, len(opts))
        v += np.tile(dv, old)
    return u, v

def _query_chunk(bounds):
    lo, hi = bounds
    u2 = _UB[lo:hi]
    v2 = _VB[lo:hi]
    tx = np.floor(-u2 / _D).astype(np.int64)
    ty = np.floor(-v2 / _D).astype(np.int64)
    best = float('inf')
    best_pair = None
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            qkey = (tx + dx + 40000) * 80000 + (ty + dy + 40000)
            pos = np.searchsorted(_UNIQ, qkey)
            pos_clip = np.minimum(pos, _UNIQ.size - 1)
            valid = (pos < _UNIQ.size) & (_UNIQ[pos_clip] == qkey)
            if not valid.any():
                continue
            bidx = np.flatnonzero(valid)
            cell = pos[valid]
            counts = (_ENDS[cell] - _STARTS[cell]).astype(np.int64)
            total = int(counts.sum())
            if total == 0:
                continue
            brep = np.repeat(bidx, counts)
            arep = (np.arange(total)
                    - np.repeat(np.cumsum(counts) - counts, counts)
                    + np.repeat(_STARTS[cell], counts))
            U = _UA[arep] + u2[brep]
            V = _VA[arep] + v2[brep]
            R = (np.maximum(np.maximum(U, V), 0)
                 - np.minimum(np.minimum(U, V), 0))
            i = int(np.argmin(R))
            if R[i] < best:
                best = float(R[i])
                best_pair = (int(_ORDER[arep[i]]), int(lo + brep[i]))
    return best, best_pair

def _decode(index, prime_exponents):
    exponents = [[0, 0, 0] for _ in prime_exponents]
    for idx in range(len(prime_exponents) - 1, -1, -1):
        p, e = prime_exponents[idx]
        opts = _options(e)
        i, j = opts[index % len(opts)]
        index //= len(opts)
        exponents[idx] = [i, j, e - i - j]
    return exponents

def best_triple(halves, D=0.002):
    global _UA, _VA, _UB, _VB, _UNIQ, _STARTS, _ENDS, _ORDER, _D
    _D = D
    ua, va = _generate(halves[0])
    cx = np.floor(ua / D).astype(np.int32)
    cy = np.floor(va / D).astype(np.int32)
    key = cx.astype(np.int64)
    del cx
    key += 40000
    key *= 80000
    key += cy.astype(np.int64) + 40000
    del cy
    order = np.argsort(key, kind='stable')
    _UA = ua[order]
    _VA = va[order]
    del ua, va
    key = key[order]
    _ORDER = order.astype(np.int32)
    del order
    uniq, starts = np.unique(key, return_index=True)
    del key
    _UNIQ = uniq
    _STARTS = starts.astype(np.int32)
    _ENDS = np.append(starts[1:], _UA.size).astype(np.int32)
    del starts
    _UB, _VB = _generate(halves[1])
    workers = min(4, os.cpu_count() or 1)
    chunk = 1_000_000
    bounds = [(lo, min(_UB.size, lo + chunk))
              for lo in range(0, _UB.size, chunk)]
    if workers == 1:
        results = [_query_chunk(b) for b in bounds]
    else:
        with Pool(workers) as pool:
            results = pool.map(_query_chunk, bounds)
    best, best_pair = min(results, key=lambda x: x[0])
    if best >= D:
        raise ValueError('search radius too small')
    factors = [1, 1, 1]
    for half, index in zip(halves, best_pair):
        for (p, _), exps in zip(half, _decode(index, half)):
            for bin_idx in range(3):
                factors[bin_idx] *= p ** exps[bin_idx]
    return sorted(factors)

def solve():
    halves = [
        [(2, 39), (3, 19), (5, 9), (23, 1)],
        [(7, 6), (11, 3), (13, 3), (17, 2), (19, 2),
         (29, 1), (31, 1), (37, 1), (41, 1), (43, 1)],
    ]
    return sum(best_triple(halves))

if __name__ == "__main__":
    print(solve())
