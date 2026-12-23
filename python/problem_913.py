"""Problem 913: Sum of minimal swap counts transforming row-major to column-major matrices of sizes n^4 by m^4, 2<=n<=m<=100.
Approach: The transpose permutation acts as multiplication by n modulo nm-1 (plus a fixed point), so its cycle count is 1 + sum_{d|nm-1} phi(d)/ord_d(n). For fourth powers, nm-1 factors as (nm-1)(nm+1)((nm)^2+1) with nm<=10^4, giving the full factorisation; orders modulo prime-power divisors are combined by lcm over all divisors.
Answer: 2101925115560555020
Link: https://projecteuler.net/problem=913
"""
import math
from functools import lru_cache


def _primes_upto(limit):
    is_p = [True] * (limit + 1)
    primes = []
    for i in range(2, limit + 1):
        if is_p[i]:
            primes.append(i)
        for p in primes:
            if p * i > limit:
                break
            is_p[p * i] = False
            if i % p == 0:
                break
    return primes


PRIMES = _primes_upto(10000)


@lru_cache(maxsize=None)
def _factorize_small(x):
    """Factorise x <= about 10^8 by trial division with primes to 10^4."""
    fac = {}
    for p in PRIMES:
        if p * p > x:
            break
        while x % p == 0:
            fac[p] = fac.get(p, 0) + 1
            x //= p
    if x > 1:
        fac[x] = fac.get(x, 0) + 1
    return fac


def swaps_pow4(n, m):
    """S(n^4, m^4): minimal swaps for the transpose permutation."""
    big_n = n ** 4
    nm = n * m
    fac = {}
    for val in (nm - 1, nm + 1, nm * nm + 1):
        for p, e in _factorize_small(val).items():
            fac[p] = fac.get(p, 0) + e
    comp_options = []
    for p, e in fac.items():
        opts = [(1, 1, 1)]
        q = 1
        prime_factors = set(_factorize_small(p - 1).keys()) | {p}
        for _ in range(1, e + 1):
            q *= p
            phi = q // p * (p - 1)
            order = phi
            for prime in prime_factors:
                while order % prime == 0 and pow(big_n, order // prime, q) == 1:
                    order //= prime
            opts.append((q, phi, order))
        comp_options.append(opts)
    total = 0
    stack = [(0, 1, 1)]
    while stack:
        idx, phi, order = stack.pop()
        if idx == len(comp_options):
            total += phi // order
            continue
        for _q, phi_q, order_q in comp_options[idx]:
            stack.append((idx + 1, phi * phi_q, math.lcm(order, order_q)))
    return nm ** 4 - 1 - total


def solve():
    return sum(swaps_pow4(n, m) for n in range(2, 101) for m in range(n, 101))


if __name__ == "__main__":
    print(solve())
