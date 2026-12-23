"""Problem 512: Sum over i <= 5*10^8 of (sum of totients of powers of i) mod (i+1).
https://projecteuler.net/problem=512
Approach: The inner sum is phi(i) times a geometric series in i, which modulo i+1 equals phi(i) for odd i and 0 for even i.  The summatory totient over odd arguments is expressed through ordinary summatory totients at halved arguments, evaluated by the Du Jiao sieve recursion.
"""
import numpy as np


def phi_prefix(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * ((limit - i * i) // i + 1)
    phi = np.arange(limit + 1, dtype=np.int64)
    for p in range(2, limit + 1):
        if sieve[p]:
            phi[p::p] -= phi[p::p] // p
    return np.cumsum(phi)


class SummatoryTotient:
    def __init__(self, limit=4_000_000):
        self.limit = limit
        self.prefix = phi_prefix(limit)
        self.memo = {}

    def __call__(self, n):
        if n <= self.limit:
            return int(self.prefix[n])
        if n in self.memo:
            return self.memo[n]
        result = n * (n + 1) // 2
        left = 2
        while left <= n:
            q = n // left
            right = n // q
            result -= (right - left + 1) * self(q)
            left = right + 1
        self.memo[n] = result
        return result


def g(n):
    summatory = SummatoryTotient()
    # Sum of phi over odd i <= n equals T(n) - T(n//2) - T(n//4) - ...
    total = summatory(n)
    n //= 2
    while n:
        total -= summatory(n)
        n //= 2
    return total


def solve(n=5 * 10**8):
    return g(n)


if __name__ == "__main__":
    print(solve())
