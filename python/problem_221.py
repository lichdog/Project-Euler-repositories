"""Problem 221: Find the 150000th Alexandrian integer.
Approach: Writing the signed triple as (a, -b, -c) with a, b, c positive gives (b - a)(c - a) = a^2 + 1, so Alexandrian integers are a(a + x)(a + y) with xy = a^2 + 1; factor a^2 + 1 for all a up to a bound by marking roots of -1 modulo primes 1 mod 4, generate the values, and double the bound until it provably covers the 150000th value (each value exceeds 4a^3).
Answer: 1884161251122450
"""
from math import isqrt

def values_upto(a_max):
    vals = [a * a + 1 for a in range(a_max + 1)]
    fac = [[] for _ in range(a_max + 1)]
    sieve = bytearray(b"\x01") * (a_max + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(a_max) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    for p in range(2, a_max + 1):
        if not sieve[p] or (p != 2 and p % 4 != 1):
            continue
        if p == 2:
            roots = [1]
        else:
            g = 2
            while pow(g, (p - 1) // 2, p) != p - 1:
                g += 1
            r = pow(g, (p - 1) // 4, p)
            roots = [r, p - r]
        for root in roots:
            for a in range(root, a_max + 1, p):
                e = 0
                while vals[a] % p == 0:
                    vals[a] //= p
                    e += 1
                if e:
                    fac[a].append((p, e))
    result = set()
    for a in range(1, a_max + 1):
        factors = fac[a] + ([(vals[a], 1)] if vals[a] > 1 else [])
        divisors = [1]
        for p, e in factors:
            divisors = [d * p ** i for d in divisors for i in range(e + 1)]
        n = a * a + 1
        for x in divisors:
            if x * x <= n:
                result.add(a * (a + x) * (a + n // x))
    return sorted(result)

def solve():
    a_max = 100000
    while True:
        values = values_upto(a_max)
        if len(values) >= 150000 and 4 * a_max ** 3 > values[149999]:
            return values[149999]
        a_max *= 2
if __name__ == "__main__":
    print(solve())
