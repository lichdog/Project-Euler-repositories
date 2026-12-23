"""Problem 956: Divisor sum of the superduperfactorial restricted by Omega(d) mod 1000.
Approach: In n-star, t appears with exponent (n-t+1)(n-t+2)/2, giving the prime
exponents e_p. The required sum is the coefficient sum over exponent vectors with
total exponent 0 mod 1000, extracted by a roots-of-unity filter in the field mod
999999001 (prime, with 1000 | mod-1): average over j of the product over p of the
geometric series in p * omega^j.
Answer: 882086212
Link: https://projecteuler.net/problem=956
"""
MOD = 999999001


def _exponents(n):
    """Prime exponents in n-star."""
    e = {}
    for t in range(2, n + 1):
        c = (n - t + 1) * (n - t + 2) // 2
        x = t
        p = 2
        while p * p <= x:
            while x % p == 0:
                e[p] = e.get(p, 0) + c
                x //= p
            p += 1 if p == 2 else 2
        if x > 1:
            e[x] = e.get(x, 0) + c
    return e


def _D_mod(n, m):
    """D(n-star, m) modulo MOD, assuming m | MOD - 1."""
    e = _exponents(n)
    # Element of exact order m.
    omega = None
    for g in range(2, 100):
        w = pow(g, (MOD - 1) // m, MOD)
        # m = 1000 = 2^3 * 5^3 and m = 6 = 2 * 3 in the uses here.
        fac = set()
        x = m
        for p in range(2, x + 1):
            while x % p == 0:
                fac.add(p)
                x //= p
        if all(pow(w, m // p, MOD) != 1 for p in fac):
            omega = w
            break
    total = 0
    wj = 1
    for _ in range(m):
        prod = 1
        for p, ep in e.items():
            z = p * wj % MOD
            if z == 1:
                s = (ep + 1) % MOD
            else:
                s = (pow(z, ep + 1, MOD) - 1) * pow(z - 1, -1, MOD) % MOD
            prod = prod * s % MOD
        total = (total + prod) % MOD
        wj = wj * omega % MOD
    return total * pow(m, -1, MOD) % MOD


def solve():
    assert _D_mod(6, 6) == 6368195719791280 % MOD
    return _D_mod(1000, 1000)


if __name__ == "__main__":
    print(solve())
