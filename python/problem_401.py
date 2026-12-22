"""Problem 401: Summatory sum of squares of divisors up to 10^15, modulo 10^9.
https://projecteuler.net/problem=401
Approach: Rewrite the sum as sum_d d^2 floor(N/d).  Terms with d <= sqrt(N)
are evaluated directly in NumPy chunks; grouping the remaining terms by
q = floor(N/d) and summing by parts reduces them to a sum of values of
the sum-of-squares polynomial at floor(N/q).
"""
import numpy as np

MOD = 10 ** 9

def _sumsq_mod(x):
    """sum_{i=1}^x i^2 (mod MOD) for an int64 NumPy array x, exactly."""
    a = x.copy()
    b = x + 1
    c = 2 * x + 1
    # Divide the product a*b*c by 2, then by 3, before reducing mod MOD.
    even = (a & 1) == 0
    a[even] //= 2
    b[~even] //= 2
    mask = (a % 3 == 0)
    a[mask] //= 3
    mask_b = (~mask) & (b % 3 == 0)
    b[mask_b] //= 3
    c[(~mask) & (~mask_b)] //= 3
    return (a % MOD) * (b % MOD) % MOD * (c % MOD) % MOD

def _sumsq_mod_scalar(x):
    return int(_sumsq_mod(np.array([x], dtype=np.int64))[0])

def solve(n=10 ** 15):
    root = int(n ** 0.5)
    while (root + 1) * (root + 1) <= n:
        root += 1
    while root * root > n:
        root -= 1
    total = 0
    chunk = 4_000_000
    # Direct terms d <= root.
    for lo in range(1, root + 1, chunk):
        hi = min(root, lo + chunk - 1)
        d = np.arange(lo, hi + 1, dtype=np.int64)
        term = (d * d % MOD) * ((n // d) % MOD) % MOD
        total = (total + int(term.sum(dtype=np.int64))) % MOD
    # Remaining terms, grouped by q = floor(n/d), summed by parts:
    #   sum_{d>root} d^2 floor(n/d)
    #     = S2(n) + sum_{q=2}^{Q} S2(floor(n/q)) - Q*S2(root),
    # where Q = floor(n/(root+1)) and S2 is the sum-of-squares function.
    q_max = n // (root + 1)
    if q_max >= 1:
        total = (total + _sumsq_mod_scalar(n)) % MOD
        total = (total - q_max % MOD * _sumsq_mod_scalar(root)) % MOD
    for lo in range(2, q_max + 1, chunk):
        hi = min(q_max, lo + chunk - 1)
        q = np.arange(lo, hi + 1, dtype=np.int64)
        vals = _sumsq_mod(n // q)
        total = (total + int(vals.sum(dtype=np.int64))) % MOD
    return total

if __name__ == "__main__":
    print(solve())
