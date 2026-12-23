"""Distinct k-Markov numbers summed over an enormous range of k.

https://projecteuler.net/problem=844

Solutions of sum x_i^2 = k prod x_i are generated from all-ones by Vieta
jumping: replacing x_i by k*(product of the others) - x_i.  A state is the
sorted tuple of its entries exceeding 1.  For k <= 9 the tree is explored
numerically with values capped at 10^18.  For k >= 10 the same tree is
explored symbolically: entries are polynomials in k, pruned when their
value at k = 10 already exceeds 10^18 (each such polynomial is increasing
for k >= 10, as its coefficients in the basis (k-10)^i are nonnegative
apart from the constant term, which the code checks).  This yields finitely
many value polynomials; each contributes P(k) for 10 <= k <= k_max(P).
Collisions between distinct polynomials are handled by evaluating directly
up to k = 31623 and checking separation of the remaining low-degree
polynomials beyond that; the tail sums are polynomial prefix sums evaluated
by Lagrange interpolation modulo 1405695061.

Answer: 101805206
"""
import math
from collections import defaultdict

MOD = 1405695061
LIMIT = 10 ** 18
DIRECT_K = 31623


def markov_values(k, cap):
    vals = {1}
    seen = {()}
    stack = [()]
    while stack:
        state = stack.pop()
        prod = 1
        for x in state:
            prod *= x
        children = []
        if len(state) < k:
            new = k * prod - 1
            if new <= cap:
                vals.add(new)
                children.append(tuple(sorted(state + (new,))))
        for i, x in enumerate(state):
            if i and x == state[i - 1]:
                continue
            new = k * (prod // x) - x
            if new <= 1:
                children.append(tuple(sorted(state[:i] + state[i + 1:])))
            elif new <= cap:
                vals.add(new)
                children.append(tuple(sorted(state[:i] + state[i + 1:]
                                             + (new,))))
        for ns in children:
            if ns not in seen:
                seen.add(ns)
                stack.append(ns)
    return vals


# Polynomials as tuples of coefficients, low to high.
def padd(a, b, sign=1):
    n = max(len(a), len(b))
    r = [(a[i] if i < len(a) else 0) + sign * (b[i] if i < len(b) else 0)
         for i in range(n)]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return tuple(r)


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return tuple(r)


def peval(a, x):
    r = 0
    for c in reversed(a):
        r = r * x + c
    return r


ONE = (1,)
K_POLY = (0, 1)


def symbolic_values(k0=10, cap=LIMIT):
    vals = {ONE}
    seen = {()}
    stack = [()]
    while stack:
        state = stack.pop()

        def add_child(ns, new):
            if peval(new, k0) <= cap:
                if new != ONE:
                    vals.add(new)
                if ns not in seen:
                    seen.add(ns)
                    stack.append(ns)

        prod = ONE
        for x in state:
            prod = pmul(prod, x)
        new = padd(pmul(K_POLY, prod), ONE, -1)
        add_child(tuple(sorted(state + (new,))), new)
        for i, x in enumerate(state):
            if i and x == state[i - 1]:
                continue
            prod_others = ONE
            for j, y in enumerate(state):
                if j != i:
                    prod_others = pmul(prod_others, y)
            new = padd(pmul(K_POLY, prod_others), x, -1)
            if new == ONE:
                ns = tuple(sorted(state[:i] + state[i + 1:]))
                if ns not in seen:
                    seen.add(ns)
                    stack.append(ns)
            else:
                add_child(tuple(sorted(state[:i] + state[i + 1:] + (new,))),
                          new)
    return vals


def shifted_coeffs(poly, shift):
    """Coefficients in the basis (x - shift)^i."""
    out = [0] * len(poly)
    for i, c in enumerate(poly):
        for j in range(i + 1):
            out[j] += c * math.comb(i, j) * shift ** (i - j)
    return out


def k_max(poly):
    if poly == ONE:
        return LIMIT
    lo, hi = 10, LIMIT
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if peval(poly, mid) <= LIMIT:
            lo = mid
        else:
            hi = mid - 1
    return lo


def poly_prefix_sum(poly, x):
    """Sum_{k=0}^{x} P(k) modulo MOD, by Lagrange interpolation."""
    if x < 0:
        return 0
    d = len(poly) - 1
    ys = []
    running = 0
    for i in range(d + 2):
        running = (running + peval(poly, i)) % MOD
        ys.append(running)
    if x < len(ys):
        return ys[x]
    n = len(ys) - 1
    pre = [1] * (n + 1)
    suf = [1] * (n + 1)
    for i in range(n + 1):
        pre[i] = (x - i) % MOD * (pre[i - 1] if i else 1) % MOD
    for i in range(n, -1, -1):
        suf[i] = (x - i) % MOD * (suf[i + 1] if i < n else 1) % MOD
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    total = 0
    for i in range(n + 1):
        num = (pre[i - 1] if i else 1) * (suf[i + 1] if i < n else 1) % MOD
        den = fact[i] * fact[n - i] % MOD
        term = ys[i] * num % MOD * pow(den, -1, MOD) % MOD
        total = total - term if (n - i) % 2 else total + term
    return total % MOD


def solve():
    assert sum(markov_values(3, 1000)) == 2797
    assert sum(markov_values(8, 10 ** 8)) == 131493335
    assert sum(sum(markov_values(k, 100)) for k in range(3, 5)) == 229
    assert sum(sum(markov_values(k, 10 ** 8)) for k in range(3, 11)) \
        == 2383369980
    total = sum(sum(markov_values(k, LIMIT)) for k in range(3, 10)) % MOD
    vals = symbolic_values()
    ranges = []
    for poly in vals:
        if len(poly) > 1:
            coeffs = shifted_coeffs(poly, 10)
            assert all(c >= 0 for c in coeffs[1:])
        ranges.append((poly, k_max(poly)))
    # Direct evaluation (distinct values) up to DIRECT_K.
    by_expiry = defaultdict(list)
    for poly, km in ranges:
        by_expiry[min(km, DIRECT_K)].append(poly)
    active = [poly for poly, _km in ranges]
    expired = set()
    for k in range(10, DIRECT_K + 1):
        total = (total + sum({peval(p, k) for p in active
                               if p not in expired})) % MOD
        for poly in by_expiry.get(k, []):
            expired.add(poly)
    # Tail: remaining polynomials must stay distinct beyond DIRECT_K.
    tail = [(p, km) for p, km in ranges if km > DIRECT_K]
    for i in range(len(tail)):
        for j in range(i + 1, len(tail)):
            diff = padd(tail[i][0], tail[j][0], -1)
            coeffs = shifted_coeffs(diff, DIRECT_K)
            assert coeffs[0] != 0
            assert all(c >= 0 for c in coeffs) or all(c <= 0 for c in coeffs)
    for poly, km in tail:
        total = (total + poly_prefix_sum(poly, km)
                 - poly_prefix_sum(poly, DIRECT_K)) % MOD
    print(total)
    return total


if __name__ == "__main__":
    solve()
