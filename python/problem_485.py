"""Problem 485: Sum over sliding windows of length 100000 of the maximum divisor count in the window, up to 10^8.
https://projecteuler.net/problem=485
Approach: Segmented prime-power sieving computes all divisor counts with NumPy; sliding-window maxima are then obtained in linear time by the prefix/suffix block decomposition.
"""
import numpy as np


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(n + 1) if sieve[i]]


def divisor_counts(u):
    prime_powers = []
    for p in primes_upto(int(u**0.5) + 1):
        q = p
        e = 1
        while q <= u:
            prime_powers.append((q, e, p))
            if q > u // p:
                break
            q *= p
            e += 1
    prime_powers.sort()
    dc = np.empty(u, dtype=np.uint16)
    block = 5_000_000
    for L in range(1, u + 1, block):
        R = min(u, L + block - 1)
        size = R - L + 1
        counts = np.ones(size, dtype=np.int32)
        rem = np.arange(L, R + 1, dtype=np.int32)
        for q, e, p in prime_powers:
            if q > R:
                break
            start = ((L + q - 1) // q) * q - L
            if start >= size:
                continue
            if e == 1:
                counts[start::q] *= 2
            else:
                counts[start::q] = counts[start::q] // e * (e + 1)
            rem[start::q] //= p
        counts[rem > 1] *= 2
        if L == 1:
            counts[0] = 1
        dc[L - 1 : R] = counts
    return dc


def S(u, k):
    dc = divisor_counts(u)
    windows = u - k + 1
    padded = np.zeros(((u + k - 1) // k) * k, dtype=np.uint16)
    padded[:u] = dc
    matrix = padded.reshape(-1, k)
    prefix = np.maximum.accumulate(matrix, axis=1).ravel()
    suffix = np.maximum.accumulate(matrix[:, ::-1], axis=1)[:, ::-1].ravel()
    window_max = np.maximum(suffix[:windows], prefix[k - 1 : k - 1 + windows])
    return int(window_max.sum(dtype=np.int64))


def solve():
    return S(100_000_000, 100_000)


if __name__ == "__main__":
    print(solve())
