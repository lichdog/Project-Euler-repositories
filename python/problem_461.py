"""Problem 461: Best approximation to pi by four terms exp(k/10000)-1, measured by the sum of squares of the indices.
https://projecteuler.net/problem=461
Approach: Split a quadruple into two pairs.  All pair sums up to pi/2 (plus a tiny margin) and all pair sums from pi/2 to pi (with the same margin) are generated; sorting the second list and binary-searching complements of the first finds the closest total to pi.  Every pair combination within a generous margin of the best floating-point error is then re-evaluated in high precision to identify the exact optimum.
Answer: {ans}
"""
import math
import numpy as np
from mpmath import mp, mpf, exp as mp_exp

def _pairs(f, lo, hi):
    """Pair sums f[a]+f[b], a<=b, with lo<=sum<=hi, and encoded pairs."""
    sums_chunks = []
    code_chunks = []
    kmax = len(f) - 1
    for a in range(kmax + 1):
        if 2 * f[a] > hi:
            break
        b_lo = max(a, int(np.searchsorted(f, lo - f[a], side="left")))
        b_hi = int(np.searchsorted(f, hi - f[a], side="right")) - 1
        if b_hi < b_lo:
            continue
        b = np.arange(b_lo, b_hi + 1, dtype=np.int64)
        sums_chunks.append(f[a] + f[b_lo:b_hi + 1])
        code_chunks.append((a * 20000 + b).astype(np.int32))
    return np.concatenate(sums_chunks), np.concatenate(code_chunks)

def solve(n=10000):
    chunk = 2000000
    # Widen the margin until the best error found is inside it; then any
    # better quadruple would also have both pair sums in the lists above.
    for delta in (1e-6, 1e-4, 1e-2, 0.1, 1.0):
        kmax = int(n * math.log(math.pi + 1 + delta)) + 2
        k = np.arange(kmax + 1, dtype=np.float64)
        f = np.exp(k / n) - 1.0
        while f[-1] > math.pi + delta:
            f = f[:-1]
        small_sums, small_codes = _pairs(f, 0.0, math.pi / 2 + delta)
        large_sums, large_codes = _pairs(
            f, math.pi / 2 - delta, math.pi + delta)
        order = np.argsort(large_sums)
        large_sums = large_sums[order]
        large_codes = large_codes[order]
        del order

        best_error = float("inf")
        for start in range(0, len(small_sums), chunk):
            s = small_sums[start:start + chunk]
            idx = np.searchsorted(large_sums, math.pi - s)
            for offset in (-1, 0):
                j = idx + offset
                valid = (j >= 0) & (j < len(large_sums))
                if valid.any():
                    errors = np.abs(
                        s[valid] + large_sums[j[valid]] - math.pi)
                    best_error = min(best_error, float(errors.min()))
        if best_error < delta:
            break
    else:
        raise AssertionError("no quadruple within the widest margin")

    # Enumerate every combination that could beat the float optimum once
    # rounding errors are allowed for, and judge them in high precision.
    margin = best_error + 1e-12
    candidates = []
    for start in range(0, len(small_sums), chunk):
        s = small_sums[start:start + chunk]
        left = np.searchsorted(large_sums, math.pi - margin - s, side="left")
        right = np.searchsorted(large_sums, math.pi + margin - s, side="right")
        for i in np.flatnonzero(right > left):
            for j in range(left[i], right[i]):
                candidates.append((int(small_codes[start + i]), int(large_codes[j])))

    mp.dps = 50
    pi_hp = mp.pi
    cache = {}
    def term(index):
        if index not in cache:
            cache[index] = mp_exp(mpf(index) / n) - 1
        return cache[index]

    best = None
    best_quad = None
    for code1, code2 in candidates:
        quad = (code1 // 20000, code1 % 20000, code2 // 20000, code2 % 20000)
        error = abs(sum(term(v) for v in quad) - pi_hp)
        if best is None or error < best:
            best = error
            best_quad = quad
    return sum(v * v for v in best_quad)

if __name__ == "__main__":
    print(solve())
