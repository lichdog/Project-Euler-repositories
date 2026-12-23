"""Average of a smallest-prime-factor exponent function.

https://projecteuler.net/problem=779

Approach: the density of integers whose smallest prime factor is p and in
which p occurs with exponent a is D(p) * (1/p^a - 1/p^(a+1)), where
D(p) = product over primes q < p of (1 - 1/q) is the density of integers
with no prime factor below p.  Summing (a-1)/p^K over a and over K >= 1
gives, for each p, D(p) / (p (p-1)^2).  The prime series converges very
fast (terms are O(1/(p^2 log p)) by Mertens' theorem) and is summed with
Decimal arithmetic over primes up to 10^6, far beyond the needed accuracy.

Answer: 0.547326103833
"""

from decimal import Decimal, getcontext


def primes_upto(n: int) -> list[int]:
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start : n + 1 : step] = b"\x00" * ((n - start) // step + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def total(limit: int = 10**6) -> Decimal:
    getcontext().prec = 50
    D = Decimal(1)  # product over q < p of (1 - 1/q)
    result = Decimal(0)
    for p in primes_upto(limit):
        result += D / (p * (p - 1) ** 2)
        D *= Decimal(p - 1) / p
    return result


def solve() -> str:
    value = total()
    text = f"{value:.12f}"
    print(text)
    return text


if __name__ == "__main__":
    solve()
