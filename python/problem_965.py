"""Problem 965: Expected minimum fractional part of the first N multiples of a uniform random number, for N = 10^4.
Approach: Between consecutive Farey fractions a/b < c/d of order N the minimum is bx - a, giving a triangular contribution 1/(2*b*d^2). Adjacent Farey pairs correspond bijectively to coprime pairs (b, d) with b + d > N, so the sum is grouped by d and the inner coprime harmonic sum is evaluated with the Moebius function in high-precision decimal arithmetic.
Answer: 0.0003452201133
Link: https://projecteuler.net/problem=965
"""
from decimal import Decimal, getcontext


def _mobius(n):
    mu = [1] * (n + 1)
    primes = []
    is_composite = [False] * (n + 1)
    mu[0] = 0
    for i in range(2, n + 1):
        if not is_composite[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            is_composite[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


def expected_value(n):
    getcontext().prec = 50
    mu = _mobius(n)
    harmonic = [Decimal(0)] * (n + 1)
    for i in range(1, n + 1):
        harmonic[i] = harmonic[i - 1] + Decimal(1) / i
    total = Decimal(0)
    for d in range(1, n + 1):
        # S = sum_{b=n-d+1..n, gcd(b,d)=1} 1/b via Moebius over divisors e of d.
        s = Decimal(0)
        e = 1
        while e * e <= d:
            if d % e == 0:
                for div in {e, d // e}:
                    if mu[div]:
                        s += mu[div] * (harmonic[n // div] - harmonic[(n - d) // div]) / div
            e += 1
        total += s / (2 * d * d)
    return total


def solve():
    return f"{expected_value(10**4):.13f}"


if __name__ == "__main__":
    print(solve())
