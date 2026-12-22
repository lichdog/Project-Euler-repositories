"""Problem 474: Number of divisors of (10^6)! ending in the digits 65432, modulo 10^16+61.
https://projecteuler.net/problem=474
Approach: A divisor ending in 65432 has exactly three factors of 2 and none of 5; writing it as 8u, the condition becomes u congruent to 8179 modulo 12500, with u coprime to 12500.  The unit group modulo 12500 is C2 x C2500 (from the moduli 4 and 3125), so multiplication by each prime is a roll of a 2 by 2500 array in discrete-log coordinates.  A knapsack DP over primes up to 10^6, with exponents given by Legendre's formula, counts the choices of prime exponents giving the target residue.
Answer: {ans}
"""
import numpy as np

MOD = 10 ** 16 + 61

def _primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]

def solve(n=10 ** 6):
    # Discrete logarithms base 2 modulo 3125.
    log_table = [-1] * 3125
    value = 1
    for exponent in range(2500):
        log_table[value] = exponent
        value = value * 2 % 3125
    dp = np.zeros((2, 2500), dtype=np.int64)
    dp[0, 0] = 1
    since_reduction = 0
    for p in _primes(n):
        if p == 2 or p == 5:
            continue
        exponent = 0
        power = p
        while power <= n:
            exponent += n // power
            if power > n // p:
                break
            power *= p
        shift_i = 1 if p % 4 == 3 else 0
        shift_j = log_table[p % 3125]
        new = dp.copy()
        for a in range(1, exponent + 1):
            sj = (a * shift_j) % 2500
            source = dp[::-1] if (a * shift_i) % 2 else dp
            if sj == 0:
                new += source
            else:
                new[:, sj:] += source[:, :-sj]
                new[:, :sj] += source[:, -sj:]
            if a % 8 == 0:
                new %= MOD
        dp = new % MOD
    target_i = 1  # 8179 mod 4 = 3
    target_j = log_table[8179 % 3125]
    return int(dp[target_i, target_j])

if __name__ == "__main__":
    print(solve())
