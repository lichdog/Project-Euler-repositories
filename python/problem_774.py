"""
Project Euler 774: Conjunctive Sequences
https://projecteuler.net/problem=774

Count sequences of length 123 with terms at most 123456789 in which
adjacent terms have non-zero bitwise AND, modulo 998244353.

Approach: let D(l, b, L, R) count such sequences of length l with
terms at most b and boundary conditions L, R on the first and last
terms, where a boundary condition is either vacuous, "odd", or
"shares a 1-bit with v".  If b is even, split according to the first
term equal to b (or none); neighbours of such a term must share a
1-bit with b, and the remaining segments have bound b-1 or smaller
length.  If b is odd, strip the lowest bit, writing terms as
2y + e.  An adjacent pair of odd terms already has non-zero AND, so
split at the first such pair: the left part has no two consecutive
odd terms, hence its halved terms form a conjunctive sequence with
bound (b-1)/2, weighted by the Fibonacci-like number of admissible
parity patterns, while the right part is counted recursively with
an "odd" left boundary.  If there is no odd-odd pair, the whole
halved sequence is conjunctive.  Boundary conditions transform
naturally under stripping the lowest bit.  Memoised recursion over
the resulting states gives c(3, 4) = 18, c(10, 6) = 2496120 and
c(100, 200) mod 998244353 = 268159379.

Answer: 459155763
"""

import sys
from functools import lru_cache

sys.setrecursionlimit(10000)
MOD = 998244353

# Boundary condition encoding: 0 = vacuous, 1 = odd, 2+v = shares a
# 1-bit with v (v = 0 is impossible).


def _phi(parity: int, condition: int) -> int:
    """Boundary condition on y when the term is 2y + parity."""
    if condition == 0:
        return 0
    if condition == 1:
        return 0 if parity == 1 else 2
    v = condition - 2
    if parity == 1 and v & 1:
        return 0
    return 2 + (v // 2)


def _satisfies(condition: int, x: int) -> bool:
    if condition == 0:
        return True
    if condition == 1:
        return x & 1 == 1
    return (x & (condition - 2)) != 0


# PATTERNS[l][e_first][e_last]: binary strings of length l with no
# consecutive ones and the given first/last bits, modulo MOD.
PATTERNS = [[[0, 0], [0, 0]] for _ in range(124)]
for _l in range(1, 124):
    for _e1 in (0, 1):
        dp = {_e1: 1}
        for _ in range(1, _l):
            nd = {}
            for prev, cnt in dp.items():
                for e in (0, 1):
                    if prev and e:
                        continue
                    nd[e] = (nd.get(e, 0) + cnt) % MOD
            dp = nd
        for _el in (0, 1):
            PATTERNS[_l][_e1][_el] = dp.get(_el, 0) if _l > 1 else int(_e1 == _el)


@lru_cache(maxsize=None)
def _count_single(b: int, left: int, right: int) -> int:
    """Count x <= b satisfying both boundary conditions (bit DP)."""
    max_bit = b.bit_length()
    if left >= 2:
        max_bit = max(max_bit, (left - 2).bit_length())
    if right >= 2:
        max_bit = max(max_bit, (right - 2).bit_length())

    @lru_cache(maxsize=None)
    def dp(pos: int, tight: bool, hit_left: bool, hit_right: bool) -> int:
        if pos < 0:
            return 1 if hit_left and hit_right else 0
        limit = ((b >> pos) & 1) if tight else 1
        total = 0
        for bit in range(limit + 1):
            nhl, nhr = hit_left, hit_right
            if left == 1 and pos == 0:
                nhl = bit == 1
            elif left >= 2 and bit and ((left - 2) >> pos) & 1:
                nhl = True
            if right == 1 and pos == 0:
                nhr = bit == 1
            elif right >= 2 and bit and ((right - 2) >> pos) & 1:
                nhr = True
            total += dp(pos - 1, tight and bit == limit, nhl, nhr)
        return total % MOD

    return dp(max_bit, True, left == 0, right == 0)


@lru_cache(maxsize=None)
def _left_no_odd_odd(p: int, b: int, left: int) -> int:
    """Sequences of length p, bound b (odd), ending odd, with no two
    consecutive odd terms and the given left boundary condition."""
    b2 = (b - 1) // 2
    total = 0
    for e1 in (0, 1):
        pat = PATTERNS[p][e1][1]
        if pat:
            total = (total + pat * _D(p, b2, _phi(e1, left), 0)) % MOD
    return total


@lru_cache(maxsize=None)
def _D(length: int, b: int, left: int, right: int) -> int:
    if left == 2 or right == 2:
        return 0
    if length == 1:
        return _count_single(b, left, right)
    if b == 0:
        return 0
    if b % 2 == 0:
        total = _D(length, b - 1, left, right)
        mask_b = 2 + b
        for p in range(1, length + 1):
            if p == 1 and not _satisfies(left, b):
                continue
            if p == length and not _satisfies(right, b):
                continue
            left_count = 1 if p == 1 else _D(p - 1, b - 1, left, mask_b)
            if not left_count:
                continue
            right_count = (
                1 if p == length else _D(length - p, b, mask_b, right)
            )
            total = (total + left_count * right_count) % MOD
        return total
    b2 = (b - 1) // 2
    total = 0
    for e1 in (0, 1):
        for el in (0, 1):
            pat = PATTERNS[length][e1][el]
            if pat:
                total = (
                    total
                    + pat * _D(length, b2, _phi(e1, left), _phi(el, right))
                ) % MOD
    for p in range(1, length):
        left_count = _left_no_odd_odd(p, b, left)
        if left_count:
            total = (total + left_count * _D(length - p, b, 1, right)) % MOD
    return total


def solve() -> int:
    answer = _D(123, 123456789, 0, 0)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
