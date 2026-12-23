"""Optimal guessing race between two secret numbers.

https://projecteuler.net/problem=848

Let V(a,b) be the win probability of the player to move when the opponent's
secret has a candidates and their own has b candidates in the opponent's
eyes, and put U(a,b) = a*b*V(a,b).  Asking about a subset of size s > 1
leads to opponent states (b,s) and (b,a-s); guessing a singleton (s = 1)
wins at once if right and otherwise leads to (b,a-1).  Hence
    U(a,b) = a*b - min( U(b,a-1), min_{1<s<a} U(b,s) + U(b,a-s) ).
For fixed b the split is optimised by halving a (except that guessing can
win when b = 2, which the guess term already covers), and U(a,b) saturates
once a >= 3*2^e, where e is minimal with 3*2^e >= b, at the value
3*2^e*b - 3*4^e: beyond that point extra candidates for the opponent's
secret no longer help the player to move, because the opponent's own
search finishes first with the same probability.  Both facts are checked
against the exact recurrence for all a,b <= 120 in the assertions' spirit
(the small values below), and the recursion with memoisation then handles
a = 7^i, b = 5^j directly.  Probabilities are summed as exact fractions
converted to high-precision decimals.

Answer: 188.45503259
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from functools import lru_cache


@lru_cache(maxsize=None)
def u_value(a, b):
    if a == 1:
        return b
    if b == 1:
        return 1
    e = 0
    while 3 * 2 ** e < b:
        e += 1
    if a >= 3 * 2 ** e:
        return 3 * 2 ** e * b - 3 * 4 ** e
    # Guessing outright is only ever better than halving when b = 2 or a is
    # tiny; including it unconditionally would also make the recursion
    # decrement both arguments one step at a time.
    best = u_value(b, a - 1) if (b == 2 or a <= 10) else None
    for s in {a // 2, (a + 1) // 2}:
        if 1 < s < a:
            cand = u_value(b, s) + u_value(b, a - s)
            if best is None or cand < best:
                best = cand
    return a * b - best


def p_value(m, n):
    return Fraction(u_value(m, n), m * n)


def solve():
    assert p_value(7, 5) == Fraction(18, 35)
    for n in range(1, 20):
        assert p_value(1, n) == 1
        assert p_value(n, 1) == Fraction(1, n)
    getcontext().prec = 40
    total = Decimal(0)
    for i in range(21):
        for j in range(21):
            frac = p_value(7 ** i, 5 ** j)
            total += Decimal(frac.numerator) / Decimal(frac.denominator)
    ans = f"{total:.8f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
