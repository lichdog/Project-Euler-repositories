"""Problem 435: Sum over x = 0..100 of the Fibonacci polynomial F_n(x) at n = 10^15, modulo 15!.
https://projecteuler.net/problem=435
Approach: Blocks of consecutive indices are combined with the Fibonacci addition formulas, tracking f_k, f_{k+1} and the two partial sums sum f_i x^i and sum f_{i+1} x^i; binary decomposition of n gives each value modulo 15!.
"""
MOD = 1307674368000

def _combine(a, b):
    fa, fa1, sa, ta, xa = a
    fb, fb1, sb, tb, xb = b
    fam1 = fa1 - fa
    f = (fa * fb1 + fam1 * fb) % MOD
    f1 = (fa1 * fb1 + fa * fb) % MOD
    s = (sa + xa * (fa * (tb - 1) + fam1 * sb)) % MOD
    t = (ta + xa * (fa1 * (tb - 1) + fa * sb)) % MOD
    return f, f1, s, t, xa * xb % MOD

def poly_value(n, x):
    result = (0, 1, 0, 1, 1)          # block of length 0
    base = (1, 1, x % MOD, (1 + x) % MOD, x % MOD)  # block of length 1
    while n:
        if n & 1:
            result = _combine(result, base)
        base = _combine(base, base)
        n >>= 1
    return result[2]

def solve():
    return sum(poly_value(10 ** 15, x) for x in range(101)) % MOD

if __name__ == "__main__":
    print(solve())
