"""Problem 605: Last eight digits of M_n(k) for n = 10^8+7, k = 10^4+7,
where M_n(k) is the product of numerator and denominator of player k's
winning probability.
https://projecteuler.net/problem=605
Approach: The game ends at round r with probability (r-1)/2^r, and the
winner is the left player of that round. Summing over rounds r congruent
to k modulo n gives a geometric series with denominator (2^n-1)^2. Any
common factor with the numerator must divide n, so the reduction is found
from prime valuations at primes dividing n.
"""
import math
from fractions import Fraction


def probability(n, k):
    """Exact winning probability of player k (for modest n)."""
    if k == 1:
        return Fraction(n * 2 ** (n - 1), (2**n - 1) ** 2)
    numerator = (k - 1) * 2 ** (2 * n - k) + (n - k + 1) * 2 ** (n - k)
    return Fraction(numerator, (2**n - 1) ** 2)


def _prime_factors(n):
    factors = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def _valuation_mersenne(p, n, cap):
    """v_p(2^n - 1), capped at cap."""
    e = 0
    while e < cap and pow(2, n, p ** (e + 1)) == 1:
        e += 1
    return e


def _reduction_factor(n, k):
    """gcd of numerator and denominator of P_n(k)."""
    g = 1
    for p in _prime_factors(n):
        if p == 2:
            continue
        v_den = 2 * _valuation_mersenne(p, n, 10**9)
        if k == 1:
            v_num = 0
            m = n
            while m % p == 0:
                m //= p
                v_num += 1
        else:
            # Numerator is 2^(n-k) * B with B = (k-1)*2^n + (n-k+1);
            # the denominator is odd, so only v_p(B) matters.
            v_num = 0
            while v_num < v_den:
                mod = p ** (v_num + 1)
                if ((k - 1) * pow(2, n, mod) + (n - k + 1)) % mod:
                    break
                v_num += 1
        g *= p ** min(v_num, v_den)
    return g


def m_last_eight(n, k):
    g = _reduction_factor(n, k)
    modulus = 10**8 * g * g
    if k == 1:
        numerator = n * pow(2, n - 1, modulus) % modulus
    else:
        numerator = (
            (k - 1) * pow(2, 2 * n - k, modulus)
            + (n - k + 1) * pow(2, n - k, modulus)
        ) % modulus
    denominator = pow(pow(2, n, modulus) - 1, 2, modulus)
    value = (numerator * denominator % modulus) // (g * g)
    return f"{value:08d}"


def solve():
    return m_last_eight(10**8 + 7, 10**4 + 7)


if __name__ == "__main__":
    print(solve())
