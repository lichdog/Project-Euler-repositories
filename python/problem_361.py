"""Problem 361: Last nine digits of a sum of selected Thue-Morse factor values.
https://projecteuler.net/problem=361
Approach: Factor counts are piecewise linear, locating each term's length and
rank.  The factor is then built by walking right-special branching nodes:
extension counts are obtained by counting special factors with a given
prefix, which reduces to counting short patterns in the Thue-Morse word.
The final factor value is summed over dyadic blocks.
"""
import math
from functools import lru_cache


def _tbit(n):
    return bin(n).count("1") & 1


@lru_cache(maxsize=None)
def _pattern_count_pow2(k, pattern):
    """Count q in [0, 2^k) with Thue-Morse substring T[q:q+len] = pattern."""
    b = len(pattern)
    if k <= 6:
        return sum(
            1 for q in range(1 << k)
            if all(_tbit(q + j) == pattern[j] for j in range(b))
        )
    comp = tuple(1 - x for x in pattern)
    m = 1 << (k - 1)
    second = _pattern_count_pow2(k - 1, comp)
    for x in range(max(0, m - b + 1), m):
        if all(_tbit(x + j) == comp[j] for j in range(b)):
            second -= 1
        if all(_tbit(m + x + j) == pattern[j] for j in range(b)):
            second += 1
    return _pattern_count_pow2(k - 1, pattern) + second


def _pattern_count_prefix(n, pattern):
    """Count q in [0, n) with T[q:q+len(pattern)] = pattern."""
    if n <= 0:
        return 0
    b = len(pattern)
    if n <= 64:
        return sum(
            1 for q in range(n)
            if all(_tbit(q + j) == pattern[j] for j in range(b))
        )
    k = n.bit_length() - 1
    m = 1 << k
    if n == m:
        return _pattern_count_pow2(k, pattern)
    comp = tuple(1 - x for x in pattern)
    rem = n - m
    interior = min(rem, max(0, m - b + 1))
    second = _pattern_count_prefix(interior, comp)
    for x in range(interior, rem):
        if all(_tbit(m + x + j) == pattern[j] for j in range(b)):
            second += 1
    return _pattern_count_pow2(k, pattern) + second


def _occ_params(i, t):
    """Occurrence characterisation of the length-t factor starting at i.

    With m = 2^(floor(log2 t)-1), occurrences are exactly the positions
    q*m + d where the block-type pattern of length at most 5 starting at q
    equals the pattern stored here.
    """
    k = t.bit_length() - 1
    m = 1 << (k - 1)
    d = i % m
    q = i // m
    blocks = (d + t - 1) // m + 1
    pattern = tuple(_tbit(q + j) for j in range(blocks))
    return m, d, pattern


def _occ_count(i, t, lo, hi):
    """Occurrences of the length-t factor at i with start in [lo, hi]."""
    if hi < lo:
        return 0
    if t == 1:
        def ones(n):
            if n <= 0:
                return 0
            k = n.bit_length() - 1
            m = 1 << k
            if n == m:
                return m // 2 if k >= 1 else 0
            return (m // 2 if k >= 1 else 0) + ((n - m) - ones(n - m))

        count1 = ones(hi + 1) - ones(lo)
        return count1 if _tbit(i) == 1 else (hi - lo + 1 - count1)
    m, d, pattern = _occ_params(i, t)
    q1 = max(0, math.ceil((lo - d) / m))
    q2 = math.floor((hi - d) / m)
    if q2 < q1:
        return 0
    return (_pattern_count_prefix(q2 + 1, pattern)
            - _pattern_count_prefix(q1, pattern))


def _special_intervals(t, length):
    """Yield (u1, u2, coef) for right-special factors of lengths in [t, length).

    For lengths u in each interval, one special factor starts at coef - u
    for each listed coefficient.  Coefficients are grouped by interval.
    """
    if t <= 1 < length:
        yield (1, 1, 1)
        yield (1, 1, 2)
    k = 0
    while (1 << k) < length:
        m = 1 << k
        if k == 0:
            intervals = [(2, 2, [2, 4])]
        else:
            intervals = [
                (m + 1, 3 * m // 2, [2, 5, 3, 4]),
                (3 * m // 2 + 1, 2 * m, [2, 4]),
            ]
        for u1, u2, coeffs in intervals:
            uu1, uu2 = max(u1, t), min(u2, length - 1)
            if uu1 > uu2:
                continue
            for a in coeffs:
                coef = a * m // 2 if (k >= 1 and u1 == m + 1 and a == 5) else a * m
                yield (uu1, uu2, coef)
        k += 1


def _extensions(i, t, length):
    """Distinct length-`length` factors with the length-t prefix at i."""
    if t >= length:
        return 1
    total = 1
    for u1, u2, coef in _special_intervals(t, length):
        total += _occ_count(i, t, coef - u2, coef - u1)
    return total


def _largest_occ(i, t, lo, hi):
    if _occ_count(i, t, lo, hi) == 0:
        return None
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if _occ_count(i, t, mid, hi) > 0:
            lo = mid
        else:
            hi = mid - 1
    return lo


def _next_branch(i, t, length):
    """Smallest right-special length u in [t, length) extending the prefix."""
    intervals = sorted(_special_intervals(t, length))
    idx = 0
    while idx < len(intervals):
        u1 = intervals[idx][0]
        group = [x for x in intervals if x[0] == u1]
        best = None
        for uu1, uu2, coef in group:
            pos = _largest_occ(i, t, coef - uu2, coef - uu1)
            if pos is not None:
                u = coef - pos
                if best is None or u < best[0]:
                    best = (u, pos)
        if best is not None:
            return best
        idx += len(group)
    return None


def _occurrence_with_next_bit(i_q, u, bit):
    if u == 1:
        for pos in range(100):
            if _tbit(pos) == _tbit(i_q) and _tbit(pos + 1) == bit:
                return pos
    m, d, pattern = _occ_params(i_q, u)
    for q in range(100000):
        if all(_tbit(q + j) == pattern[j] for j in range(len(pattern))):
            pos = q * m + d
            if _tbit(pos + u) == bit:
                return pos
    raise AssertionError("occurrence not found")


def _select_factor(length, rank):
    """Starting position of the rank-th (0-based) leading-1 factor."""
    i, t, r = 1, 1, rank
    while t < length:
        branch = _next_branch(i, t, length)
        if branch is None:
            break
        u, pos = branch
        i0 = _occurrence_with_next_bit(pos, u, 0)
        count0 = _extensions(i0, u + 1, length)
        if r < count0:
            i, t = i0, u + 1
        else:
            r -= count0
            i = _occurrence_with_next_bit(pos, u, 1)
            t = u + 1
    return i


def _substring_value_mod(i, length, mod=10 ** 9):
    pow2_of_len = [pow(2, 1 << k, mod) for k in range(62)]
    block = [0] * 62
    for k in range(61):
        comp = (pow2_of_len[k] - 1 - block[k]) % mod
        block[k + 1] = (block[k] * pow2_of_len[k] + comp) % mod
    result = 0
    pos, remaining = i, length
    while remaining:
        max_k = remaining.bit_length() - 1
        align = (pos & -pos).bit_length() - 1 if pos else 60
        k = min(max_k, align)
        size = 1 << k
        value = block[k] if _tbit(pos // size) == 0 else (
            pow2_of_len[k] - 1 - block[k]) % mod
        result = (result * pow2_of_len[k] + value) % mod
        pos += size
        remaining -= size
    return result


def _factor_count(length):
    if length <= 1:
        return 2 * length
    k = length.bit_length() - 1
    m = 1 << k
    if length <= m + 1:
        return 3 * m - 2 + 2 * (length - m)
    if length <= 3 * m // 2 + 1:
        return 4 * length - m - 4
    return 2 * length + 2 * m - 2


def _cumulative(length):
    """Number of A-values with binary length at most `length`, including 0."""
    total = 1
    l = 1
    while l <= length:
        k = l.bit_length() - 1
        m = 1 << k
        segments = [(m, m + 2), (m + 2, 3 * m // 2 + 2),
                    (3 * m // 2 + 2, 2 * m)] if k >= 1 else [(1, 2)]
        for a, b in segments:
            aa = max(a, l, m)
            bb = min(b, 2 * m, length + 1) if k >= 1 else min(b, length + 1)
            if aa < bb:
                total += (_factor_count(aa) + _factor_count(bb - 1)) * (bb - aa) // 4
        l = 2 * m if k >= 1 else 2
    return total


def _a_value_mod(n):
    if n == 0:
        return 0
    lo, hi = 1, 10 ** 10
    while lo < hi:
        mid = (lo + hi) // 2
        if _cumulative(mid) > n:
            hi = mid
        else:
            lo = mid + 1
    length = lo
    rank = n - _cumulative(length - 1)
    start = _select_factor(length, rank)
    return _substring_value_mod(start, length)


def solve():
    return f"{sum(_a_value_mod(10 ** k) for k in range(1, 19)) % 10 ** 9:09d}"


if __name__ == "__main__":
    print(solve())
