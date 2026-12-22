"""Problem 330: A modular value derived from a series involving Euler's number.
https://projecteuler.net/problem=330
Approach: Writing a(n)=(A(n)e+B(n))/n! gives A(n)+B(n)=n!-A(n); modulo each prime factor of 77777777, A(n) is periodic with period p(p-1) for n>=p, and A at the reduced index is computed blockwise using Lucas' theorem, then combined by CRT.
"""
import math
import numpy as np


def binom_table(p):
    table = np.zeros((p, p), dtype=np.int64)
    table[:, 0] = 1
    for i in range(1, p):
        table[i, 1:i + 1] = (table[i - 1, :i] + table[i - 1, 1:i + 1]) % p
    return table


def A_mod_prime(n, p):
    """Return A(n) modulo prime p, for n < p^2."""
    table = binom_table(p)
    if n < p:
        values = [0] * (n + 1)
        for k in range(n + 1):
            values[k] = (
                math.factorial(k)
                + sum(int(table[k, j]) * values[j] for j in range(k))
            ) % p
        return values[n]
    a, b = divmod(n, p)
    # block_sums[t, b] = sum_{k0<=b} C(b, k0) A(t*p+k0) (mod p)
    block_sums = np.zeros((a, p), dtype=np.int64)
    factorials = np.array([math.factorial(i) % p for i in range(p)], dtype=np.int64)
    for block_index in range(a + 1):
        upto = p if block_index < a else b
        base = np.zeros(p, dtype=np.int64)
        if block_index > 0:
            base = (table[block_index, :block_index] @ block_sums[:block_index]) % p
        block = np.zeros(p, dtype=np.int64)
        for k0 in range(upto):
            total = int(base[k0])
            if k0:
                total += int(table[k0, :k0] @ block[:k0])
            if block_index == 0:
                total += int(factorials[k0])
            block[k0] = total % p
        if block_index < a:
            block_sums[block_index] = (table @ block) % p
        else:
            total = int(base[b])
            if b:
                total += int(table[b, :b] @ block[:b])
            return total % p


def solve():
    modulus = 77_777_777
    n = 10**9
    result = 0
    combined_modulus = 1
    for p in (7, 11, 73, 101, 137):
        period = p * (p - 1)
        reduced = p + (n - p) % period
        residue = A_mod_prime(reduced, p)
        step = ((residue - result) * pow(combined_modulus, -1, p)) % p
        result += combined_modulus * step
        combined_modulus *= p
    # A(n)+B(n) = n! - A(n), and n! is 0 modulo 77777777.
    return (-result) % modulus


if __name__ == "__main__":
    print(solve())
