"""Problem 487: Sum, over primes near 2e9, of a double power sum S_10000(10^12) reduced modulo each prime.
https://projecteuler.net/problem=487
Approach: S_k(n) is a polynomial in n of degree k+2; for each prime, build its first k+3 values and evaluate at 10^12 by O(k) Lagrange interpolation.
"""

K = 10000
N = 10**12


def primes_in_range(lo, hi):
    sieve = bytearray(b"\x01") * (hi - lo + 1)
    for p in range(2, int(hi**0.5) + 1):
        start = max(p * p, (lo + p - 1) // p * p)
        if start <= hi:
            sieve[start - lo :: p] = b"\x00" * ((hi - start) // p + 1)
    return [lo + i for i, is_p in enumerate(sieve) if is_p and lo + i >= 2]


def s_mod_prime(p):
    deg = K + 2
    # y[i] = S_K(i) mod p for i = 0..deg, built incrementally.
    y = [0] * (deg + 1)
    power_sum = 0
    running = 0
    for i in range(1, deg + 1):
        power_sum = (power_sum + pow(i, K, p)) % p
        running = (running + power_sum) % p
        y[i] = running
    x = N % p
    if x <= deg:
        return y[x]
    # Lagrange at points 0..deg.
    pre = [1] * (deg + 2)
    for i in range(deg + 1):
        pre[i + 1] = pre[i] * (x - i) % p
    suf = [1] * (deg + 2)
    for i in range(deg, -1, -1):
        suf[i] = suf[i + 1] * (x - i) % p
    factorials = [1] * (deg + 2)
    for i in range(1, deg + 2):
        factorials[i] = factorials[i - 1] * i % p
    total = 0
    for i in range(deg + 1):
        numerator = pre[i] * suf[i + 1] % p
        denominator = factorials[i] * factorials[deg - i] % p
        term = y[i] * numerator % p * pow(denominator, p - 2, p) % p
        if (deg - i) % 2:
            total -= term
        else:
            total += term
    return total % p


def solve():
    return sum(s_mod_prime(p) for p in primes_in_range(2 * 10**9, 2 * 10**9 + 2000))


if __name__ == "__main__":
    print(solve())
