"""Smallest integer occurring in exactly a given number of Pythagorean triples.

https://projecteuler.net/problem=827

For N = 2^a * prod p_i^{e_i} * prod q_j^{f_j} with p_i = 1 (mod 4) and
q_j = 3 (mod 4), put B = prod (2e_i+1), A = prod (2f_j+1) and
c = 1 if a = 0 else 2a-1.  Counting representations of N^2 as a sum of two
squares (Gaussian integers) gives (B-1)/2 triples with N as hypotenuse and
(cAB-1)/2 triples with N as a leg, so the total T satisfies B(cA+1) = 2T+2.
For each T = 10^k we enumerate the possible B, c, A from the factorisation
of T+1 (Pollard rho) and, for each, build the cheapest N realising A and B:
a factor 2e+1 of A or B becomes an exponent e on a prime of the matching
residue class, larger exponents on smaller primes, optimised by DP over
divisors.  Candidates are compared by logarithm and the winner is rebuilt
modulo 409120391.

Answer: 397289979
"""
import math
import random
from functools import lru_cache

MOD = 409120391


def is_probable_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # deterministic for n < 3.3e24
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    rng = random.Random(n)
    while True:
        x = rng.randrange(n)
        c = rng.randrange(1, n)
        y, d = x, 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factorise(n, out=None):
    if out is None:
        out = {}
    if n == 1:
        return out
    if is_probable_prime(n):
        out[n] = out.get(n, 0) + 1
        return out
    d = pollard(n)
    factorise(d, out)
    factorise(n // d, out)
    return out


def divisors(factors):
    divs = [1]
    for p, e in factors.items():
        divs = [d * p ** i for d in divs for i in range(e + 1)]
    return divs


def primes_in_class(residue, count=60):
    out, n = [], 3
    while len(out) < count:
        if n % 4 == residue and is_probable_prime(n):
            out.append(n)
        n += 2
    return out


PRIMES_1 = primes_in_class(1)
PRIMES_3 = primes_in_class(3)


def cheapest_realisation(value, primes):
    """Minimise prod primes[i]^e_i subject to prod (2e_i+1) = value.

    Returns (log of minimum, list of (prime, exponent)).
    """
    divs = sorted(divisors(factorise(value)))

    @lru_cache(maxsize=None)
    def dp(v, i, max_factor):
        if v == 1:
            return (0.0, ())
        best = None
        for d in divs:
            if d < 3 or d > max_factor or v % d:
                continue
            e = (d - 1) // 2
            rest = dp(v // d, i + 1, d)
            if rest is None:
                continue
            cand = (e * math.log(primes[i]) + rest[0],
                    ((primes[i], e),) + rest[1])
            if best is None or cand[0] < best[0]:
                best = cand
        return best

    return dp(value, 0, value)


def q_value(t):
    """Q(t) as (log Q(t), Q(t) mod MOD, exact Q(t) if small enough)."""
    best = None
    for b in divisors(factorise(t + 1)):
        if b % 2 == 0:
            continue
        r = 2 * (t + 1) // b - 1
        cost_b, fac_b = cheapest_realisation(b, PRIMES_1)
        for c in divisors(factorise(r)):
            a_val = r // c
            a_exp = 0 if c == 1 else (c + 1) // 2
            cost_a, fac_a = cheapest_realisation(a_val, PRIMES_3)
            log_n = a_exp * math.log(2) + cost_a + cost_b
            if best is None or log_n < best[0]:
                mod_n = pow(2, a_exp, MOD)
                exact = 2 ** a_exp if log_n < 50 else None
                for p, e in fac_a + fac_b:
                    mod_n = mod_n * pow(p, e, MOD) % MOD
                    if exact is not None:
                        exact *= p ** e
                best = (log_n, mod_n, exact)
    return best


def solve():
    assert q_value(5)[2] == 15
    assert q_value(10)[2] == 48
    assert q_value(1000)[2] == 8064000
    ans = sum(q_value(10 ** k)[1] for k in range(1, 19)) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
