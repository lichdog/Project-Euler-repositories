"""Problem 196: Sum S(5678027) and S(7208785), where S(n) sums primes in row n of the integer triangle that belong to a prime triplet.
Approach: A prime belongs to a triplet exactly when it has two prime neighbours among its eight, or a prime neighbour that does; this depends only on rows n-2 to n+2, whose primality is found with an odd-only segmented sieve and neighbour counts with numpy shifts.
Answer: 322303240771079935
"""
import numpy as np

def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(2, n + 1) if sieve[i]]

PRIMES = primes_upto(6000000)

def row_sum(n):
    start = (n - 3) * (n - 2) // 2 + 1
    end = (n + 2) * (n + 3) // 2
    first_odd = start if start % 2 else start + 1
    size = (end - first_odd) // 2 + 1
    is_prime = bytearray(b"\x01") * size
    if first_odd == 1:
        is_prime[0] = 0
    for p in PRIMES:
        if p * p > end:
            break
        if p == 2:
            continue
        lo = max(p * p, (start + p - 1) // p * p)
        if lo % 2 == 0:
            lo += p
        idx = (lo - first_odd) // 2
        if idx < size:
            is_prime[idx::p] = b"\x00" * ((size - 1 - idx) // p + 1)
    prime_flags = np.frombuffer(bytes(is_prime), dtype=np.uint8).astype(bool)
    rows = []
    for r in range(n - 2, n + 3):
        r_start = (r - 1) * r // 2 + 1
        arr = np.zeros(n + 3, dtype=bool)
        first = r_start if r_start % 2 else r_start + 1
        count = (r_start + r - 1 - first) // 2 + 1
        idx = (first - first_odd) // 2
        arr[first - r_start::2][:count] = prime_flags[idx:idx + count]
        if r_start <= 2 <= r_start + r - 1:
            arr[2 - r_start] = True
        rows.append(arr)
    def neighbour_counts(i):
        counts = np.zeros(n + 3, dtype=np.int8)
        for dr in (-1, 0, 1):
            row = rows[i + dr]
            counts[1:] += row[:-1]
            counts += row
            counts[:-1] += row[1:]
        return counts - rows[i]
    centres = [rows[i] & (neighbour_counts(i) >= 2) for i in (1, 2, 3)]
    near_centre = np.zeros(n + 3, dtype=bool)
    for centre in centres:
        near_centre[1:] |= centre[:-1]
        near_centre |= centre
        near_centre[:-1] |= centre[1:]
    member = rows[2] & (centres[1] | near_centre)
    r_start = (n - 1) * n // 2 + 1
    values = np.arange(r_start, r_start + n, dtype=np.int64)
    return int(values[member[:n]].sum())

def solve():
    return row_sum(5678027) + row_sum(7208785)
if __name__ == "__main__":
    print(solve())
