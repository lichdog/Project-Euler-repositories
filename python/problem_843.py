"""Possible eventual periods of the neighbour-difference circle map.

https://projecteuler.net/problem=843

Modulo 2 the map is linear: (Ta)_i = a_{i-1} + a_{i+1} over F2, i.e.
multiplication by u = x + x^(-1) = x^(-1)(x+1)^2 in F2[x]/(x^n+1).  The
standard Ducci argument (divide an eventual cycle by any common power of
two; the period is then detected modulo 2, and conversely every binary
cycle is an integer cycle of 0s and 1s) identifies the possible integer
periods with the possible periods of this binary map.  Writing n = 2^s m
with m odd, the stable image is the ring F2[x]/(h^(2^s)) where
h = (x^m+1)/(x+1).  Factorising h over F2 (distinct-degree factorisation
plus trace-map splitting), the period contributed by a factor g^e is the
multiplicative order of u modulo g^e: order modulo g from factoring
2^(deg g)-1 (Pollard rho), lifted to g^e by repeated doubling.  Possible
periods are lcms of the contributions over all choices of exponents.

Answer: 2816775424692
"""
import itertools
import math
import random

random.seed(1)


def deg(p):
    return p.bit_length() - 1


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pdivmod(a, b):
    q, db = 0, deg(b)
    while a and deg(a) >= db:
        s = deg(a) - db
        q ^= 1 << s
        a ^= b << s
    return q, a


def pmod(a, b):
    return pdivmod(a, b)[1] if b != 1 else 0


def pmulmod(a, b, m):
    return pmod(pmul(a, b), m)


def ppowmod(a, e, m):
    r = 1
    while e:
        if e & 1:
            r = pmulmod(r, a, m)
        a = pmulmod(a, a, m)
        e >>= 1
    return r


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def pinv(a, m):
    r0, r1, s0, s1 = m, a, 0, 1
    while r1:
        q, r = pdivmod(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, s0 ^ pmul(q, s1)
    return pmod(s0, m)


def split_equal_degree(f, d):
    if deg(f) == d:
        return [f]
    while True:
        a = random.getrandbits(deg(f))
        if a == 0:
            continue
        t, cur = 0, a
        for _ in range(d):
            t ^= cur
            cur = pmulmod(cur, cur, f)
        for cand in (t, t ^ 1):
            g = pgcd(f, cand)
            if 1 < deg(g) < deg(f):
                return (split_equal_degree(g, d)
                        + split_equal_degree(pdivmod(f, g)[0], d))


def factor_squarefree(f):
    fac, d, x, h = [], 1, 0b10, 0b10
    while deg(f) >= 2 * d:
        h = pmulmod(h, h, f)
        g = pgcd(f, h ^ x)
        if deg(g) > 0:
            fac.extend(split_equal_degree(g, d))
            f = pdivmod(f, g)[0]
            if deg(f) == 0:
                break
            h = pmod(h, f)
        d += 1
    if deg(f) > 0:
        fac.append(f)
    return fac


def is_probable_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    while True:
        x, c = random.randrange(n), random.randrange(1, n)
        y, d = x, 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factor_int(n, res=None):
    if res is None:
        res = {}
    if n == 1:
        return res
    if is_probable_prime(n):
        res[n] = res.get(n, 0) + 1
        return res
    d = pollard(n)
    factor_int(d, res)
    factor_int(n // d, res)
    return res


def order_in_field(u, g):
    if pmod(u, g) == 1:
        return 1
    t = (1 << deg(g)) - 1
    for q in factor_int(t):
        while t % q == 0 and ppowmod(u, t // q, g) == 1:
            t //= q
    return t


def periods(n):
    s, m = 0, n
    while m % 2 == 0:
        m //= 2
        s += 1
    if m == 1:
        return {1}
    h = (1 << m) - 1
    fac = factor_squarefree(h)
    prod = 1
    for g in fac:
        prod = pmul(prod, g)
    assert prod == h
    pp_orders = []
    for g in fac:
        u = pmulmod(0b101, pinv(0b10, g), g)
        base = order_in_field(u, g)
        orders = [1]
        mod = 1
        for _e in range(1, (1 << s) + 1):
            mod = pmul(mod, g)
            ue = pmulmod(0b101, pinv(0b10, mod), mod)
            t = base
            while ppowmod(ue, t, mod) != 1:
                t *= 2
            orders.append(t)
        pp_orders.append(orders)
    out = set()
    for exps in itertools.product(*[range(len(o)) for o in pp_orders]):
        t = 1
        for orders, e in zip(pp_orders, exps):
            t = t * orders[e] // math.gcd(t, orders[e])
        out.add(t)
    return out


def s_value(n_max):
    all_periods = set()
    for n in range(3, n_max + 1):
        all_periods |= periods(n)
    return sum(all_periods)


def solve():
    assert s_value(6) == 6
    assert s_value(30) == 20381
    ans = s_value(100)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
