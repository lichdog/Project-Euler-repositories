"""Problem 211: Sum all n below 64,000,000 whose divisor-square sum sigma_2(n) is a perfect square.
Approach: Sieve smallest prime factors, then compute sigma_2 for all n in doubling blocks from n = p * m: if p does not divide m the prime part contributes a factor 1 + p^2, otherwise the p-part factor grows from A to A * p^2 + 1. Values fit exactly in float64, and squares are detected by rounding the square root.
Answer: 1922364685
"""
import numpy as np

def solve():
    n_max = 64000000
    lim = 8000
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
    sigma = np.zeros(n_max, dtype=np.float64)
    part = np.zeros(n_max, dtype=np.float64)  # sigma_2 of the spf prime power part
    sigma[1] = part[1] = 1
    bound = 1
    while bound < n_max - 1:
        hi = min(2 * bound + 1, n_max)
        for start in range(bound + 1, hi, 2000000):
            end = min(start + 2000000, hi)
            n = np.arange(start, end, dtype=np.int64)
            p = spf[start:end].astype(np.int64)
            p = np.where(p == 0, n, p)
            m = n // p
            p2 = (p * p).astype(np.float64)
            divides = m % p == 0
            new_part = np.where(divides, part[m] * p2 + 1, p2 + 1)
            part[start:end] = new_part
            sigma[start:end] = np.where(divides, sigma[m] / part[m] * new_part,
                                         sigma[m] * (p2 + 1))
        bound = hi - 1
    del spf, part
    total = 0
    for start in range(1, n_max, 4000000):
        end = min(start + 4000000, n_max)
        s = sigma[start:end]
        root = np.rint(np.sqrt(s))
        mask = root * root == s
        total += int(np.nonzero(mask)[0].sum()) + start * int(mask.sum())
    return total
if __name__ == "__main__":
    print(solve())
