"""Sum over k of triplet-trick distances F(6^k, 10^k).

https://projecteuler.net/problem=876

Approach: the quantity Q = a^2+b^2+c^2-2ab-2bc-2ca is invariant
under the three operations (replacing a by 2(b+c)-a preserves
(a-b-c)^2-4bc, etc.).  If a coordinate can become 0 then
Q = d^2 must be a perfect square.  For fixed a, b this gives
(a+b-c)^2 - d^2 = 4ab, so c is determined by a factor pair of
4ab; there are only finitely many such c, enumerated below.

For the distance f(a,b,c), write x=b+c-a, y=c+a-b, z=a+b-c, so
Q = -(xy+yz+zx) and the operations become reflections
(x,y,z) -> (-x, y+2x, z+2x) and cyclically.  A coordinate is 0
iff two of x,y,z sum to 0.  The orbit of such a target
hyperplane under the reflections consists of hyperplanes
p^2 x + q^2 y + r^2 z = 0 where p,q,r are nonnegative integers,
one of them the sum of the other two, exactly one of them even;
this is because reflecting a coefficient triple (p^2,q^2,r^2)
replaces one root by the sum of the other two.  Rewriting
p^2 x+q^2 y+r^2 z=0 in terms of a,b,c gives, in the case
r=p+q, the relation c/r = a/p + b/q, and cyclically for the
other cases; the applicable case is the one where the largest
of a,b,c exceeds the sum of the other two (which must happen
when Q >= 0 and a,b,c > 0).  Hence, for c > a+b, t=p/q must
satisfy bt^2+(a+b-c)t+a=0, i.e. t = (-z +/- d)/(2b) with
z=a+b-c; cyclically for b > a+c.  Reversing the root-triple
operations is the subtractive Euclidean algorithm on (p,q),
so f(a,b,c) is the minimum, over the two roots t, of the
number of subtractive Euclidean steps for p/q (the sum of its
continued-fraction terms).  Checks: F(6,10)=17, F(36,100)=179.

Answer: 457019806569269
"""
import math
from fractions import Fraction


def cf_steps(p, q):
    steps = 0
    while p and q:
        if p > q:
            steps += p // q
            p %= q
        else:
            steps += q // p
            q %= p
    return steps


def f(a, b, c):
    q_form = a * a + b * b + c * c - 2 * a * b - 2 * b * c - 2 * c * a
    if q_form < 0:
        return 0
    d = math.isqrt(q_form)
    if d * d != q_form:
        return 0
    if c > a + b:
        z = a + b - c
        roots = [Fraction(-z + s * d, 2 * b) for s in (1, -1)]
    elif b > a + c:
        y = c + a - b
        roots = [Fraction(-y + s * d, 2 * a) for s in (1, -1)]
    elif a > b + c:
        x = b + c - a
        roots = [Fraction(-x + s * d, 2 * c) for s in (1, -1)]
    else:
        return 0
    vals = [cf_steps(t.numerator, t.denominator) for t in roots if t > 0]
    return min(vals) if vals else 0


def F(k):
    a, b = 6**k, 10**k
    n = 4 * a * b  # = 2^(2k+2) * 3^k * 5^k
    cs = set()
    for e2 in range(2 * k + 3):
        for e3 in range(k + 1):
            base = (1 << e2) * 3**e3
            for e5 in range(k + 1):
                u0 = base * 5**e5
                for u in (u0, -u0):
                    v = n // u
                    if (u + v) % 2:
                        continue
                    c = a + b - (u + v) // 2
                    if c >= 1:
                        cs.add(c)
    return sum(f(a, b, c) for c in cs)


def solve():
    assert F(1) == 17
    assert F(2) == 179
    return sum(F(k) for k in range(1, 19))


if __name__ == "__main__":
    print(solve())
