"""Problem 498: Absolute coefficient in the remainder of x^n upon division by (x-1)^m, for huge n and m.
https://projecteuler.net/problem=498
Approach: Expanding in powers of x-1 and using the partial alternating binomial sum gives C(n,d)*C(n-d-1,m-d-1); evaluate modulo the prime 999999937 with Lucas' theorem.
"""

MOD = 999999937


def binom_small_k(n, k):
    """C(n, k) mod MOD for 0 <= k << MOD (n may be huge), or 0 if k < 0."""
    if k < 0:
        return 0
    if k > n:
        return 0
    num = 1
    for i in range(k):
        num = num * ((n - i) % MOD) % MOD
    den = 1
    for i in range(2, k + 1):
        den = den * i % MOD
    return num * pow(den, MOD - 2, MOD) % MOD


def binom_mod_prime(n, k):
    """C(n, k) mod MOD via Lucas; each digit binomial has a small side here."""
    if k < 0 or k > n:
        return 0
    result = 1
    while n or k:
        ni, ki = n % MOD, k % MOD
        if ki > ni:
            return 0
        result = result * binom_small_k(ni, min(ki, ni - ki)) % MOD
        n //= MOD
        k //= MOD
    return result


def coefficient(n, m, d):
    return binom_small_k(n, d) * binom_mod_prime(n - d - 1, m - d - 1) % MOD


def solve():
    return coefficient(10**13, 10**12, 10**4)


if __name__ == "__main__":
    print(solve())
