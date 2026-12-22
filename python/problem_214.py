"""Problem 214: Sum the primes below 40,000,000 whose totient chain has length 25.
Approach: Sieve smallest prime factors and compute phi for all values in doubling blocks from n = p * m; then iterate phi simultaneously for all primes with numpy until reaching 1, counting chain lengths.
Answer: 1677366278943
"""
import numpy as np

def solve():
    n_max = 40000000
    lim = 6325
    sieve = bytearray(b"\x01") * (lim + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(lim ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    spf = np.zeros(n_max, dtype=np.int32)
    for p in range(2, lim + 1):
        if sieve[p]:
            seg = spf[p * p::p]
            seg[seg == 0] = p
    primes = np.nonzero(spf == 0)[0][2:].astype(np.int64)  # drop 0 and 1
    phi = np.zeros(n_max, dtype=np.int32)
    phi[1] = 1
    bound = 1
    while bound < n_max - 1:
        hi = min(2 * bound + 1, n_max)
        for start in range(bound + 1, hi, 2000000):
            end = min(start + 2000000, hi)
            n = np.arange(start, end, dtype=np.int64)
            p = spf[start:end].astype(np.int64)
            p = np.where(p == 0, n, p)
            m = n // p
            phi[start:end] = phi[m] * np.where(m % p == 0, p, p - 1)
        bound = hi - 1
    del spf
    values = (primes - 1).astype(np.int32)
    steps = np.ones(len(values), dtype=np.int32)  # chain length of p - 1 so far
    while np.any(values > 1):
        active = values > 1
        values[active] = phi[values[active]]
        steps[active] += 1
    return int(primes[steps + 1 == 25].sum())
if __name__ == "__main__":
    print(solve())
