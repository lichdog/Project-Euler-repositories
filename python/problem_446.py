"""Problem 446: Sum of retraction counts R(n^4+4) for n up to 10^7, modulo 1000000007.
https://projecteuler.net/problem=446
Approach: R(m) = h(m) - m with h(m) = prod_{p^e||m} (1 + p^e); n^4+4 factors as ((n+1)^2+1)((n-1)^2+1) with coprime odd parts, so sieve the odd prime factors (all 1 mod 4) of m^2+1 for all m using roots of x^2 = -1 modulo p.
"""
from array import array
import numpy as np

MOD = 1_000_000_007


def _primes_1mod4(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = np.flatnonzero(np.frombuffer(sieve, dtype=np.uint8))
    return primes[primes % 4 == 1].astype(np.int64)


def _sqrt_minus_one(p):
    a = 2
    while pow(a, (p - 1) // 2, p) != p - 1:
        a += 1
    return pow(a, (p - 1) // 4, p)


def _h_values(n):
    """H(m) = prod_{odd p^e || m^2+1} (1 + p^e) mod MOD, for m = 0..n+1."""
    size = n + 2
    m_vals = np.arange(size, dtype=np.int64)
    rem = m_vals * m_vals + 1
    rem[1::2] //= 2  # odd m: exactly one factor of 2
    h = np.ones(size, dtype=np.int64)
    primes = _primes_1mod4(n + 1)
    split = 10_000
    for p in primes[primes <= split]:
        p = int(p)
        root = _sqrt_minus_one(p)
        for r in (root, p - root):
            idx = slice(r, size, p)
            sub = rem[idx].copy()
            exp = np.ones(len(sub), dtype=np.int64)
            sub //= p
            while True:
                again = sub % p == 0
                if not np.any(again):
                    break
                sub[again] //= p
                exp[again] += 1
            rem[idx] = sub
            factor = (1 + np.power(p, exp, dtype=np.int64)) % MOD
            h[idx] = h[idx] * factor % MOD
    # Large primes: few hits per prime, process events directly.
    rem_arr = array("q", rem.tobytes())
    h_arr = array("q", h.tobytes())
    for p in primes[primes > split]:
        p = int(p)
        root = _sqrt_minus_one(p)
        factor1 = 1 + p
        for r in (root, p - root):
            m = r
            while m < size:
                value = rem_arr[m] // p
                exp = 1
                while value % p == 0:
                    value //= p
                    exp += 1
                rem_arr[m] = value
                if exp == 1:
                    h_arr[m] = h_arr[m] * factor1 % MOD
                else:
                    h_arr[m] = h_arr[m] * (1 + pow(p, exp, MOD)) % MOD
                m += p
    rem = np.frombuffer(rem_arr, dtype=np.int64).copy()
    h = np.frombuffer(h_arr, dtype=np.int64).copy()
    # Remaining remainder is 1 or a prime > n+1.
    big = rem > 1
    h[big] = h[big] * ((1 + rem[big]) % MOD) % MOD
    return h


def solve(n=10 ** 7):
    h = _h_values(n)
    ns = np.arange(1, n + 1, dtype=np.int64)
    h_val = h[2:n + 2] * h[0:n] % MOD
    h_val[1::2] = h_val[1::2] * 5 % MOD  # n even: factor from 2^2
    n2 = ns * ns % MOD
    n4 = n2 * n2 % MOD
    diff = (h_val - n4 - 4) % MOD
    return int(np.sum(diff, dtype=np.int64) % MOD)


if __name__ == "__main__":
    print(solve())
