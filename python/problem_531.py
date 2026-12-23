"""Problem 531: Sum of least CRT solutions x = phi(n) (mod n), x = phi(m) (mod m) over 10^6 <= n < m < 1005000.
https://projecteuler.net/problem=531
Approach: Sieve Euler's totient once, then solve each pair of congruences with the non-coprime Chinese remainder theorem (zero when incompatible).
"""
from math import gcd


def totients(limit):
    phi = list(range(limit))
    for p in range(2, limit):
        if phi[p] == p:
            for multiple in range(p, limit, p):
                phi[multiple] -= phi[multiple] // p
    return phi


def g(a, n, b, m):
    d = gcd(n, m)
    if (b - a) % d:
        return 0
    # x = a + n*t with t = ((b-a)/d) * (n/d)^{-1} modulo m/d.
    t = ((b - a) // d * pow(n // d, -1, m // d)) % (m // d)
    return a + n * t


def solve(lo=10**6, hi=1_005_000):
    phi = totients(hi)
    total = 0
    for n in range(lo, hi):
        pn = phi[n]
        for m in range(n + 1, hi):
            total += g(pn, n, phi[m], m)
    return total


if __name__ == "__main__":
    print(solve())
