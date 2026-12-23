"""Problem 549: Sum of s(i), the least m with i dividing m!, for i up to 10^8.
https://projecteuler.net/problem=549
Approach: s(n) is the maximum over prime powers p^e exactly dividing n of the least m with v_p(m!) >= e; factorise in segments with NumPy, dividing out primes up to 10^4 (any remaining factor is prime).
"""
import numpy as np


def prime_power_threshold(p, e):
    """Least m such that v_p(m!) >= e."""
    lo, hi = 1, p * e
    while lo < hi:
        mid = (lo + hi) // 2
        v, q = 0, mid
        while q:
            q //= p
            v += q
        if v >= e:
            hi = mid
        else:
            lo = mid + 1
    return lo


def S(limit):
    root = int(limit**0.5) + 1
    sieve = bytearray(b"\x01") * (root + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(root**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((root - i * i) // i + 1)
    primes = [i for i in range(2, root + 1) if sieve[i]]
    thresholds = {}
    for p in primes:
        e, power = 1, p
        while power <= limit:
            thresholds[(p, e)] = prime_power_threshold(p, e)
            if power > limit // p:
                break
            power *= p
            e += 1

    total = 0
    block = 2_000_000
    for lo in range(2, limit + 1, block):
        hi = min(limit + 1, lo + block)
        rem = np.arange(lo, hi, dtype=np.int64)
        best = np.zeros(hi - lo, dtype=np.int64)
        for p in primes:
            start = (-lo) % p
            idx = np.arange(start, hi - lo, p)
            active = idx
            active_vals = rem[idx]
            e = 0
            while active.size:
                e += 1
                active_vals = active_vals // p
                rem[active] = active_vals
                best[active] = np.maximum(best[active], thresholds[(p, e)])
                mask = active_vals % p == 0
                active = active[mask]
                active_vals = active_vals[mask]
        # Any remaining factor > 1 is prime (a composite would have a
        # factor <= sqrt(limit), already divided out).
        best = np.maximum(best, rem)
        total += int(best.sum())
    return total


def solve():
    return S(10**8)


if __name__ == "__main__":
    print(solve())
