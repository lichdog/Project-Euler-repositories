"""Project Euler 813: a huge XOR-power modulo a prime.
https://projecteuler.net/problem=813

Approach: 11 is x^3 + x + 1 over GF(2) and the exponent is
8^12 * 12^8 = 2^52 * 3^8.  Frobenius gives
(x^3 + x + 1)^(2^52) = y^3 + y + 1 with y = x^(2^52); raising that to
3^8 = 6561 in GF(2)[y] (carryless arithmetic on Python integers) gives
a polynomial g of degree 19683, and the answer is g(2^(2^52)) modulo
10^9+7 by Horner evaluation.

Answer: 14063639
"""
MOD = 10**9 + 7


def _clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def _clpow(a, e):
    r = 1
    while e:
        if e & 1:
            r = _clmul(r, a)
        a = _clmul(a, a)
        e >>= 1
    return r


def solve():
    g = _clpow(0b1011, 6561)
    x = pow(2, 1 << 52, MOD)
    ans = 0
    for i in range(g.bit_length() - 1, -1, -1):
        ans = ans * x % MOD
        if g >> i & 1:
            ans = (ans + 1) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
