"""Passes needed in the binary-deletion game up to 10^5.

https://projecteuler.net/problem=882

Approach: a pile is a binary string (leading zeros stripped).
Dr One deletes a 1 and Dr Zero deletes a 0, so each pile is a
partisan combinatorial game.  In fact every pile is a number:
if L is the maximum value obtained by deleting a 1 and R the
minimum value obtained by deleting a 0, then L < R, and the
value is the simplest dyadic rational strictly between L and R
(or floor(L)+1 when there is no 0 to delete).  This is proved
by induction on the length of the string using the simplicity
rule for numbers; the code verifies L < R for every string
that occurs.  Pile size k occurs k times, so the whole position
has value V = sum_k k*f(binary(k)), where f is the pile value.
A pass by Dr Zero is equivalent to adding a component of value
-1.  With s passes the total value is V-s, and Dr One, to move,
wins exactly when this is positive; hence Dr Zero needs
s = ceil(V) passes.  Checks: S(2)=2, S(5)=17, S(10)=64.

Answer: 15800662276
"""
from fractions import Fraction
from functools import lru_cache


def _simplest_between(lo, hi):
    """Simplest dyadic rational strictly between lo and hi (0 <= lo < hi)."""
    d = 1
    while True:
        n = lo.numerator * d // lo.denominator + 1
        if Fraction(n, d) < hi:
            return Fraction(n, d)
        d *= 2


@lru_cache(maxsize=None)
def pile_value(s):
    """Value of a binary string s with no leading zeros ('' is empty)."""
    if not s:
        return Fraction(0)
    left = []
    right = []
    for i, bit in enumerate(s):
        t = (s[:i] + s[i + 1:]).lstrip("0")
        if bit == "1":
            left.append(pile_value(t))
        else:
            right.append(pile_value(t))
    lo = max(left)
    if not right:
        return Fraction(lo.numerator // lo.denominator + 1)
    hi = min(right)
    assert lo < hi
    return _simplest_between(lo, hi)


def S(n):
    total = sum(k * pile_value(bin(k)[2:]) for k in range(1, n + 1))
    # ceil of a positive Fraction
    return -(-total.numerator // total.denominator)


def solve():
    assert S(2) == 2
    assert S(5) == 17
    assert S(10) == 64
    return S(10 ** 5)


if __name__ == "__main__":
    print(solve())
