"""Problem 365: Sum of a huge binomial coefficient modulo products of three primes.
https://projecteuler.net/problem=365
Approach: Lucas' theorem gives the binomial coefficient modulo each prime
between 1000 and 5000; the triple moduli are then combined by the Chinese
remainder theorem in vectorised blocks over the third prime.
"""
import numpy as np


def _primes_between(lo, hi):
    sieve = bytearray(b"\x01") * (hi + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:hi + 1:i] = b"\x00" * (((hi - i * i) // i) + 1)
    return [i for i in range(lo + 1, hi) if sieve[i]]


def _binom_mod_prime(n, k, p):
    fact = [1] * p
    for i in range(1, p):
        fact[i] = fact[i - 1] * i % p
    result = 1
    while n or k:
        ni, ki = n % p, k % p
        if ki > ni:
            return 0
        result = result * fact[ni] % p
        result = result * pow(fact[ki] * fact[ni - ki] % p, p - 2, p) % p
        n //= p
        k //= p
    return result


def solve():
    primes = _primes_between(1000, 5000)
    residues = [_binom_mod_prime(10 ** 18, 10 ** 9, p) for p in primes]
    m = len(primes)
    p_arr = np.array(primes, dtype=np.int64)
    a_arr = np.array(residues, dtype=np.int64)
    # inv[i, j] = inverse of primes[i] modulo primes[j].
    inv = np.zeros((m, m), dtype=np.int64)
    for i, p in enumerate(primes):
        for j, q in enumerate(primes):
            if i != j:
                inv[i, j] = pow(p % q, -1, q)
    # All pairs (q, r) with q < r, sorted by q so that pairs with q > i
    # form a suffix for each i.
    q_idx, r_idx = np.triu_indices(m, k=1)
    order = np.lexsort((r_idx, q_idx))
    q_idx, r_idx = q_idx[order], r_idx[order]
    q_vals = p_arr[q_idx]
    r_vals = p_arr[r_idx]
    a_r = a_arr[r_idx]
    inv_qr = inv[q_idx, r_idx]
    # First pair index with q > i, for each i.
    starts = np.searchsorted(q_idx, np.arange(m) + 1, side="left")
    total = 0
    for i, p in enumerate(primes):
        start = int(starts[i])
        if start >= len(q_idx):
            break
        # Combine p and q for every q, then restrict to pairs q > i.
        x_q = residues[i] + p * (((a_arr - residues[i]) * inv[i]) % p_arr)
        x = x_q[q_idx[start:]]
        pq = p * q_vals[start:]
        r = r_vals[start:]
        inv_pq = inv[i, r_idx[start:]] * inv_qr[start:] % r
        t = ((a_r[start:] - x) % r) * inv_pq % r
        total += int((x + pq * t).sum())
    return total


if __name__ == "__main__":
    print(solve())
