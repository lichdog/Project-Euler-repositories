"""Problem 932: Sum of all concatenation numbers ab = (a+b)^2 with at most 16 digits.
Approach: If b has d digits and s = a+b, then b = s(10^d-s)/(10^d-1), so
10^d-1 divides s(s-1).  Since gcd(s, s-1) = 1, for each prime power dividing
10^d-1 we must have s congruent to 0 or 1 modulo it; enumerate those residue
classes by CRT for each d, recover a and b, and sum the distinct values s^2.
Answer: 72673459417881349
Link: https://projecteuler.net/problem=932
"""
import math
import random


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    # Deterministic Miller-Rabin bases for n < 3.3e24.
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard_rho(n):
    if n % 2 == 0:
        return 2
    rng = random.Random(12345 + n)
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


def _factor(n, out):
    if n == 1:
        return
    if _is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = _pollard_rho(n)
    _factor(d, out)
    _factor(n // d, out)


def _prime_powers(n):
    factors = {}
    _factor(n, factors)
    return [p**e for p, e in factors.items()]


def _total(max_digits):
    values = set()
    for d in range(1, max_digits):
        M = 10**d
        mod = M - 1
        # Residue classes s mod (10^d-1) with s = 0 or 1 modulo each prime power.
        solutions = [(0, 1)]
        for q in _prime_powers(mod):
            new = []
            for residue, modulus in solutions:
                inv = pow(modulus, -1, q)
                for target in (0, 1):
                    t = ((target - residue) * inv) % q
                    new.append((residue + modulus * t, modulus * q))
            solutions = new
        for residue, _ in solutions:
            for s in (residue, residue + mod):
                if s <= 1 or s >= M:
                    continue
                if (s * (s - 1)) % mod != 0:
                    continue
                b = s * (M - s) // mod
                a = s - b
                if a <= 0 or len(str(b)) != d:
                    continue
                if len(str(a)) + d > max_digits:
                    continue
                values.add(s * s)
    return sum(values)


def solve():
    return _total(16)


if __name__ == "__main__":
    print(solve())
