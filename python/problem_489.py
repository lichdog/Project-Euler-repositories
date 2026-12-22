"""Problem 489: Sum, over a and b in ranges, of the smallest n maximising a gcd of two shifted cubic values.
https://projecteuler.net/problem=489
Approach: The resultant bounds the gcd; away from 2 and primes dividing a the full prime power is attainable with a unique root, and the remaining prime powers are lifted digit by digit, then combined by CRT.
"""
from itertools import product


def prime_divisors(n):
    out = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def vp(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def crt(r1, m1, r2, m2):
    inv = pow(m1 % m2, -1, m2)
    t = ((r2 - r1) * inv) % m2
    return r1 + m1 * t, m1 * m2


def G(a, b):
    S = a**6 + 27 * b * b
    special = sorted(set(prime_divisors(a)) | {2})
    s0 = S
    for p in special:
        while s0 % p == 0:
            s0 //= p
    residues = [(0, 1)]
    if s0 > 1:
        v = (-3 * b * pow(pow(a, 3, s0), -1, s0)) % s0
        n0 = a * (v - 1) * pow(2, -1, s0) % s0
        residues = [(n0, s0)]
    for p in special:
        bound = 3 * vp(a, p) + vp(S, p)
        roots = [0]
        modulus = 1
        for e in range(1, bound + 1):
            new_modulus = modulus * p
            lifted = []
            for r in roots:
                for d in range(p):
                    n = r + d * modulus
                    if (pow(n, 3, new_modulus) + b) % new_modulus == 0 and (
                        pow(n + a, 3, new_modulus) + b
                    ) % new_modulus == 0:
                        lifted.append(n)
            if not lifted:
                break
            roots = lifted
            modulus = new_modulus
        residues = [
            crt(r, m, root, modulus) for (r, m), root in product(residues, roots)
        ]
    return min(r for r, _ in residues)


def H(A, B):
    return sum(G(a, b) for a in range(1, A + 1) for b in range(1, B + 1))


def solve():
    return H(18, 1900)


if __name__ == "__main__":
    print(solve())
