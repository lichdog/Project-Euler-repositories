"""Products of two triangular numbers that are perfect squares.

https://projecteuler.net/problem=833

T_a and T_b have square product iff they have the same squarefree part d.
With x = 2a+1, T_a = (x^2-1)/8, so x^2 - 8d s^2 = 1: a Pell equation whose
solutions form a chain x_k = T_k(x_0), s_k = s_0 U_{k-1}(x_0) (Chebyshev
polynomials) from the fundamental solution x_0, an odd integer >= 3 that is
not itself T_m(y) for odd y >= 3 and m >= 2.  For a pair of chain indices
i < j (shifted by one) the square root of the product is
    P_{i,j}(x_0) = ((x_0^2-1)/8) U_i(x_0) U_j(x_0).
For each pair (i,j) we sum P_{i,j}(x) over fundamental odd x with
P_{i,j}(x) <= 10^35.  That sum G_P(X) is computed by subtracting the
non-fundamental x = T_m(y) contributions:
    G_P(X) = (sum over all odd x <= X of P(x))
             - sum_{m>=2} G_{P o T_m}(Y_m),
where Y_m is the largest odd y with T_m(y) <= X; polynomial sums over odd
x are Lagrange prefix sums modulo 136101521, and small X are enumerated
directly.

Answer: 43884302
"""
from functools import lru_cache

MOD = 136101521
DIRECT = 2000


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % MOD
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return tuple(r)


def padd(a, b, sign=1):
    n = max(len(a), len(b))
    r = [((a[i] if i < len(a) else 0)
          + sign * (b[i] if i < len(b) else 0)) % MOD for i in range(n)]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return tuple(r)


def peval(a, x):
    r = 0
    for c in reversed(a):
        r = (r * x + c) % MOD
    return r


def cheb_t(m):
    if m == 0:
        return (1,)
    a, b = (1,), (0, 1)
    for _ in range(2, m + 1):
        a, b = b, padd(pmul((0, 2), b), a, -1)
    return b


def cheb_u(m):
    if m == 0:
        return (1,)
    a, b = (1,), (0, 2)
    for _ in range(2, m + 1):
        a, b = b, padd(pmul((0, 2), b), a, -1)
    return b


T_POLYS = [cheb_t(m) for m in range(64)]
U_POLYS = [cheb_u(m) for m in range(64)]


def compose(p, q):
    r = (p[-1],)
    for c in reversed(p[:-1]):
        r = padd(pmul(r, q), (c,))
    return r


def lagrange_prefix(ys, x):
    n = len(ys) - 1
    if x < len(ys):
        return ys[x] % MOD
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


def sum_odd(p, x_max):
    if x_max < 3:
        return 0
    deg = len(p) - 1
    ys, running = [], 0
    for i in range(deg + 2):
        running = (running + peval(p, 2 * i + 3)) % MOD
        ys.append(running)
    return lagrange_prefix(ys, (x_max - 3) // 2)


def cheb_t_val(m, y, cap):
    if m == 0:
        return 1
    a, b = 1, y
    for _ in range(2, m + 1):
        a, b = b, 2 * y * b - a
        if b > cap:
            return b
    return b


def _fundamental_small():
    nonfund = set()
    y = 3
    while y <= DIRECT:
        m = 2
        while True:
            v = cheb_t_val(m, y, DIRECT)
            if v > DIRECT:
                break
            nonfund.add(v)
            m += 1
        y += 2
    return [x for x in range(3, DIRECT + 1, 2) if x not in nonfund]


FUND_SMALL = _fundamental_small()


@lru_cache(maxsize=None)
def g_value(p, x_max):
    if x_max < 3:
        return 0
    if x_max <= DIRECT:
        return sum(peval(p, x) for x in FUND_SMALL if x <= x_max) % MOD
    total = sum_odd(p, x_max)
    m = 2
    while cheb_t_val(m, 3, x_max) <= x_max:
        lo, hi = 0, (x_max - 3) // 2
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if cheb_t_val(m, 2 * mid + 3, x_max) <= x_max:
                lo = mid
            else:
                hi = mid - 1
        total = (total - g_value(compose(p, T_POLYS[m]), 2 * lo + 3)) % MOD
        m += 1
    return total


def p_poly(i, j):
    base = pmul((MOD - 1, 0, 1), pmul(U_POLYS[i], U_POLYS[j]))
    inv8 = pow(8, -1, MOD)
    return tuple(c * inv8 % MOD for c in base)


def p_val_exact(i, j, x):
    def u(m):
        if m == 0:
            return 1
        a, b = 1, 2 * x
        for _ in range(2, m + 1):
            a, b = b, 2 * x * b - a
        return b

    return (x * x - 1) // 8 * u(i) * u(j)


def s_value(n):
    total = 0
    j = 1
    while p_val_exact(0, j, 3) <= n:
        for i in range(j):
            if p_val_exact(i, j, 3) > n:
                continue
            lo, hi = 0, int((8 * n + 1) ** 0.5) // 2 + 1
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if p_val_exact(i, j, 2 * mid + 3) <= n:
                    lo = mid
                else:
                    hi = mid - 1
            total = (total + g_value(p_poly(i, j), 2 * lo + 3)) % MOD
        j += 1
    return total


def solve():
    assert s_value(100) == 155
    assert s_value(100000) == 1479802
    assert s_value(10 ** 9) == 241614948794 % MOD
    ans = s_value(10 ** 35)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
