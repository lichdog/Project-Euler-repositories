"""Problem 1021: Sum of distinct integer values of 40320*n/f(n).
Approach: f is multiplicative; for a prime power p^e its local factor is
p-2 if e=1 and p^(e-2)(p-1)^2 if e>=2.  Hence, apart from the impossible
case of 2 exactly to the first power, n/f(n) is a product over primes of
p/(p-2) (exponent 1) or (p/(p-1))^2 (exponent at least 2).  Writing the
chosen primes with types A/B, integrality of r times the product is a set
of demand-versus-supply inequalities for each prime: a type-A prime p
demands the prime factors of p-2, a type-B prime demands twice those of
p-1, and a prime q supplies v_q(r) plus 1 or 2 according to its type.
Building the chosen set in increasing order, the next prime's shifted
factors must already be present (or divide r) within their remaining
capacity, which enumerates exactly the valid sets.  This reproduces
S(1/4)=16 and S(1)=208.
Answer: 40883985436
Link: https://projecteuler.net/problem=1021
"""
import sys
from fractions import Fraction

sys.setrecursionlimit(10000)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def distinct_values(r):
    def factorize(n):
        d = {}
        p = 2
        while p * p <= n:
            while n % p == 0:
                d[p] = d.get(p, 0) + 1
                n //= p
            p += 1 if p == 2 else 2
        if n > 1:
            d[n] = d.get(n, 0) + 1
        return d

    caps = {}
    for p, e in factorize(r.numerator).items():
        caps[p] = caps.get(p, 0) + e
    for p, e in factorize(r.denominator).items():
        caps[p] = caps.get(p, 0) - e

    values = set()

    def rec(last, value):
        if value.denominator == 1:
            values.add(int(value))
        allowed = sorted(caps)
        candidates = []
        for typ in (1, 2):  # 1 = type A, 2 = type B
            stack = [(0, 1, ())]
            while stack:
                idx, smooth, exps = stack.pop()
                if idx == len(allowed):
                    q = smooth + 2 if typ == 1 else smooth + 1
                    if q > last and is_prime(q) and not (typ == 1 and q == 2):
                        candidates.append((q, typ, exps, smooth))
                    continue
                p = allowed[idx]
                cap = caps[p]
                max_e = (cap if typ == 1 else cap // 2) if cap > 0 else 0
                if typ == 1 and p == 2:
                    max_e = 0
                val = 1
                for e in range(max_e + 1):
                    stack.append(
                        (idx + 1, smooth * val, exps + (((p, e),) if e else ()))
                    )
                    val *= p
        candidates.sort()
        for q, typ, exps, smooth in candidates:
            for p, e in exps:
                caps[p] -= typ * e
            old_cap = caps.get(q)
            caps[q] = (old_cap or 0) + typ
            rec(q, value * Fraction(q**typ, smooth**typ))
            if old_cap is None:
                del caps[q]
            else:
                caps[q] = old_cap
            for p, e in exps:
                caps[p] += typ * e

    rec(1, r)
    return values


def S(r):
    return sum(distinct_values(r))


def solve():
    return S(Fraction(40320))


if __name__ == "__main__":
    assert S(Fraction(1, 4)) == 16
    assert S(Fraction(1)) == 208
    print(solve())
