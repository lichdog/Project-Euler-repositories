"""A binomial-weighted power sum at a huge index, modulo prime cubes.

https://projecteuler.net/problem=830

Writing k^n in the falling-factorial basis gives, with
D_j = sum_i (-1)^(j-i) C(j,i) i^n = j! S(n,j),
    S(n) = sum_j C(n,j) 2^(n-j) D_j.
Modulo p^3 the terms with j >= 3p vanish, since a product of j consecutive
integers then contains at least three factors of p.  For the remaining
j < 3p we evaluate D_j directly and C(n,j) p-adically (valuation plus unit
part modulo p^3), for p = 83, 89, 97, and combine by CRT.

Answer: 254179446930484376
"""
import math

PRIMES = (83, 89, 97)


def binom_padic(n, j, p, mod):
    """Return (valuation, unit part mod p^3) of C(n, j)."""
    val = 0
    unit = 1
    for i in range(j):
        x = n - i
        while x % p == 0:
            x //= p
            val += 1
        unit = unit * (x % mod) % mod
    for i in range(1, j + 1):
        x = i
        while x % p == 0:
            x //= p
            val -= 1
        unit = unit * pow(x % mod, -1, mod) % mod
    return val, unit


def s_mod_prime_cube(n, p):
    mod = p ** 3
    total = 0
    for j in range(min(n, 3 * p - 1) + 1):
        d_j = 0
        for i in range(j + 1):
            term = math.comb(j, i) * pow(i, n, mod)
            d_j = d_j - term if (j - i) % 2 else d_j + term
        d_j %= mod
        if d_j == 0:
            continue
        val, unit = binom_padic(n, j, p, mod)
        if val >= 3:
            continue
        total = (total + unit * p ** val * pow(2, n - j, mod) * d_j) % mod
    return total


def crt(remainders, moduli):
    x, m = 0, 1
    for r, mod in zip(remainders, moduli):
        t = (r - x) * pow(m, -1, mod) % mod
        x += m * t
        m *= mod
    return x % m


def s_value(n):
    moduli = [p ** 3 for p in PRIMES]
    return crt([s_mod_prime_cube(n, p) for p in PRIMES], moduli)


def solve():
    assert s_value(10) == 142469423360
    for n in range(0, 30):
        direct = sum(math.comb(n, k) * k ** n for k in range(n + 1))
        assert s_value(n) == direct % (83 * 89 * 97) ** 3
    ans = s_value(10 ** 18)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
