"""Project Euler 806: Nim-losing positions along the optimal Hanoi path.
https://projecteuler.net/problem=806

Approach: by time-reversal symmetry f(n) = k(2^n - 1)/2 where k counts
positions whose peg counts (a, b, c) satisfy a xor b xor c = 0.  The
occurrence counts F(a, b, c) have generating function
(1 + x + z + xy + yz - y^2) / (1 - x^2 - y^2 - z^2 - 2xyz); expanding
the denominator gives a finite sum over s of multinomial terms, evaluated
modulo 10^9+7 with precomputed factorials and NumPy vectorisation.  For
n = 100000 there are 729 xor-zero triples, generated bit by bit with the
carry of a + b + c = n.

Answer: 94394343
"""
import numpy as np

MOD = 1_000_000_007


def solve(n=100000):
    fact = np.ones(n + 1, dtype=np.int64)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    invfact = np.ones(n + 1, dtype=np.int64)
    invfact[n] = pow(int(fact[n]), MOD - 2, MOD)
    for i in range(n, 0, -1):
        invfact[i - 1] = invfact[i] * i % MOD
    pow2 = np.ones(n + 1, dtype=np.int64)
    for i in range(1, n + 1):
        pow2[i] = pow2[i - 1] * 2 % MOD

    def h(a, b, c):
        if a < 0 or b < 0 or c < 0 or (a - b) % 2 or (a - c) % 2:
            return 0
        s = np.arange(a % 2, min(a, b, c) + 1, 2, dtype=np.int64)
        terms = fact[(a + b + c - s) // 2]
        terms = terms * invfact[(a - s) // 2] % MOD
        terms = terms * invfact[(b - s) // 2] % MOD
        terms = terms * invfact[(c - s) // 2] % MOD
        terms = terms * invfact[s] % MOD
        terms = terms * pow2[s] % MOD
        return int(terms.sum() % MOD)

    def f(a, b, c):
        return (
            h(a, b, c)
            + h(a - 1, b, c)
            + h(a, b, c - 1)
            + h(a - 1, b - 1, c)
            + h(a, b - 1, c - 1)
            - h(a, b - 2, c)
        ) % MOD

    triples = []

    def rec(bit, carry, a, b, c):
        if bit > 20:
            if carry == 0 and a + b + c == n:
                triples.append((a, b, c))
            return
        nb = (n >> bit) & 1
        for bits in [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]:
            s = sum(bits) + carry
            if s % 2 == nb:
                rec(
                    bit + 1,
                    s // 2,
                    a | (bits[0] << bit),
                    b | (bits[1] << bit),
                    c | (bits[2] << bit),
                )

    rec(0, 0, 0, 0, 0)
    k = sum(f(a, b, c) for a, b, c in triples) % MOD
    ans = k * (pow(2, n, MOD) - 1) % MOD * pow(2, MOD - 2, MOD) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
