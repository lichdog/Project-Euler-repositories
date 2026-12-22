"""Problem 358: Digit sum of the cyclic number with given prefix and suffix.
https://projecteuler.net/problem=358
Approach: A cyclic number is the repetend of 1/p for a full-reptend prime p.
The prefix bounds p, the suffix fixes p modulo 100000, and the surviving
prime is checked for full order; digit pairs then sum to 9.
"""


def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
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


def solve():
    # Prefix 00000000137 (11 digits) means 137 <= 10^11 / p < 138 approx.
    lo = 10 ** 11 // 138
    hi = 10 ** 11 // 137
    # Suffix: C * p = 10^L - 1, so 56789 * p = -1 (mod 100000).
    residue = (-pow(56789, -1, 100000)) % 100000
    candidates = []
    p = lo + ((residue - lo) % 100000)
    while p <= hi:
        if _is_prime(p) and 10 ** 11 // p == 137:
            # Full reptend: order of 10 modulo p is p - 1.
            if all(pow(10, (p - 1) // q, p) != 1 for q in _prime_factors(p - 1)):
                candidates.append(p)
        p += 100000
    assert len(candidates) == 1, candidates
    p = candidates[0]
    # Digits i and i + (p-1)/2 sum to 9.
    return 9 * (p - 1) // 2


if __name__ == "__main__":
    print(solve())
