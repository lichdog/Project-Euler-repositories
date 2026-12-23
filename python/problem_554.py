"""Problem 554: Sum over Fibonacci board sizes of maximal non-attacking centaur placements.
https://projecteuler.net/problem=554
Approach: The placement count is C(n) = 8*binom(2n,n) - 3n^2 - 2n - 7; for huge n the binomial is evaluated modulo 100000007 by Lucas's theorem, with factorials at the needed points built by segmented pairwise products.
"""
import numpy as np

MOD = 100_000_007


def range_product(lo, hi):
    """Product of lo..hi modulo MOD, by pairwise reduction in chunks."""
    result = 1
    chunk = 5_000_000
    start = lo
    while start <= hi:
        end = min(hi, start + chunk - 1)
        a = np.arange(start, end + 1, dtype=np.int64)
        while a.size > 1:
            if a.size % 2:
                last = a[-1]
                a = a[:-1]
            else:
                last = None
            a = (a[0::2] * a[1::2]) % MOD
            if last is not None:
                a = np.append(a, last)
        if a.size:
            result = result * int(a[0]) % MOD
        start = end + 1
    return result


def factorial_values(points):
    values = {}
    current = 0
    current_fact = 1
    for point in sorted(set(points)):
        if point > current:
            current_fact = current_fact * range_product(current + 1, point) % MOD
            current = point
        values[point] = current_fact
    return values


def solve():
    fib = [0, 1]
    while len(fib) <= 90:
        fib.append(fib[-1] + fib[-2])
    # Lucas digit pairs for binom(2F_i, F_i), i = 2..90.
    queries = []  # per i, list of (a, b) digit binomials, or None for zero
    points = []
    for i in range(2, 91):
        n = fib[i]
        pairs = []
        top, bottom = 2 * n, n
        while top or bottom:
            a, b = top % MOD, bottom % MOD
            if b > a:
                pairs = None
                break
            pairs.append((a, b))
            points.extend([a, b, a - b])
            top //= MOD
            bottom //= MOD
        queries.append((n, pairs))
    factorials = factorial_values(points)
    total = 0
    for n, pairs in queries:
        if pairs is None:
            binom = 0
        else:
            binom = 1
            for a, b in pairs:
                binom = (
                    binom
                    * factorials[a]
                    % MOD
                    * pow(factorials[b] * factorials[a - b] % MOD, MOD - 2, MOD)
                    % MOD
                )
        c = (8 * binom - 3 * (n % MOD) ** 2 - 2 * (n % MOD) - 7) % MOD
        total = (total + c) % MOD
    return total


if __name__ == "__main__":
    print(solve())
