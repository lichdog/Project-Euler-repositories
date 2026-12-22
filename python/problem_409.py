"""Problem 409: Winning Nim positions with distinct pile sizes below 2^n.
https://projecteuler.net/problem=409
Approach: Character sums over F_2^n give the number of losing unordered
positions (xor zero) in closed form involving two binomial coefficients
with huge tops, evaluated modulo 1,000,000,007 by Lucas's theorem; the
ordered positions asked for are n! times as many.
"""
import numpy as np

MOD = 1_000_000_007

def _prod_range(lo, hi):
    """Product of lo..hi modulo MOD, by pairwise multiplication."""
    if lo > hi:
        return 1
    a = np.arange(lo, hi + 1, dtype=np.int64) % MOD
    while a.size > 1:
        if a.size % 2:
            a = np.append(a, 1)
        a = a[0::2] * a[1::2] % MOD
    return int(a[0])

def _binom_huge_top(top_mod, bottom):
    """C(T, bottom) mod MOD where T mod MOD = top_mod and bottom < MOD,
    using Lucas's theorem (higher base-MOD digits of bottom are zero)."""
    if bottom > top_mod:
        return 0
    num = _prod_range(top_mod - bottom + 1, top_mod)
    den = _prod_range(1, bottom)
    return num * pow(den, MOD - 2, MOD) % MOD

def solve(n=10 ** 7):
    # Unordered total C(2^n - 1, n); losing unordered positions L satisfy
    #   L = 2^{-n} [ C(2^n-1, n) + (2^n-1) * coeff ],
    # where coeff is the x^n coefficient of (1-x^2)^{2^{n-1}-1} (1-x).
    total = _binom_huge_top((pow(2, n, MOD) - 1) % MOD, n)
    if n % 2 == 0:
        k = n // 2
        coeff = _binom_huge_top((pow(2, n - 1, MOD) - 1) % MOD, k)
        if k % 2 == 1:
            coeff = -coeff
    else:
        k = (n - 1) // 2
        coeff = _binom_huge_top((pow(2, n - 1, MOD) - 1) % MOD, k)
        if k % 2 == 0:
            coeff = -coeff
    losing = (total + (pow(2, n, MOD) - 1) * coeff) % MOD
    losing = losing * pow(pow(2, n, MOD), MOD - 2, MOD) % MOD
    winning_unordered = (total - losing) % MOD
    return winning_unordered * _prod_range(1, n) % MOD

if __name__ == "__main__":
    print(solve())
