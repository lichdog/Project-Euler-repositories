"""Problem 291: Count Panaitopol primes below 5x10^15.
Approach: Such a prime must be n^2+(n+1)^2, so the values 2n^2+2n+1 are sieved directly: a prime q = 1 mod 4 divides one exactly for two residue classes of n modulo q, found from a square root of -1 modulo q.
Answer: 4037525
"""
import math
import numpy as np

def _primes_1mod4(limit):
    size = limit // 2 + 1
    sieve = bytearray(b"\x01") * size
    sieve[0] = 0
    for i in range(3, math.isqrt(limit) + 1, 2):
        if sieve[i // 2]:
            start = i * i // 2
            sieve[start::i] = b"\x00" * (((size - 1 - start) // i) + 1)
    idx = np.where(np.frombuffer(sieve, dtype=np.uint8))[0]
    primes = (2 * idx + 1).astype(np.int64)
    return primes[primes % 4 == 1]

def _roots(q):
    # Residues n mod q with 2n^2+2n+1 = 0, i.e. (2n+1)^2 = -1 (mod q).
    g = np.zeros_like(q)
    remaining = np.ones(len(q), bool)
    mask = remaining & (q % 8 == 5)
    g[mask] = 2
    remaining &= ~mask
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97):
        if not remaining.any():
            break
        squares = {(i * i) % p for i in range(1, p)}
        nonres = [r for r in range(1, p) if r not in squares]
        mask = remaining & np.isin(q % p, nonres)
        g[mask] = p
        remaining &= ~mask
    for i in np.where(remaining)[0]:
        qq = int(q[i])
        cand = 2
        while pow(cand, (qq - 1) // 2, qq) != qq - 1:
            cand += 1
        g[i] = cand
    result = np.ones_like(q)
    base = g.copy()
    exp = (q - 1) // 4
    while np.any(exp):
        odd = (exp & 1) == 1
        result[odd] = (result[odd] * base[odd]) % q[odd]
        exp //= 2
        if np.any(exp):
            base = (base * base) % q
    inv2 = (q + 1) // 2
    return ((result - 1) * inv2) % q, ((-result - 1) * inv2) % q

def _is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def solve():
    limit = 5 * 10 ** 15
    nmax = (math.isqrt(2 * limit - 1) - 1) // 2
    while 2 * nmax * nmax + 2 * nmax + 1 >= limit:
        nmax -= 1
    comp = np.zeros(nmax + 1, dtype=bool)
    comp[0] = True
    qmax = math.isqrt(limit)
    primes = _primes_1mod4(qmax)
    r1, r2 = _roots(primes)
    small = primes <= 5000
    for qq, a, b in zip(primes[small], r1[small], r2[small]):
        comp[int(a)::int(qq)] = True
        comp[int(b)::int(qq)] = True
    idx = np.where(~small)[0]
    for start in range(0, len(idx), 200000):
        sel = idx[start:start + 200000]
        qq = primes[sel]
        for roots in (r1[sel], r2[sel]):
            counts = (nmax - roots) // qq + 1
            total = int(counts.sum())
            starts = np.zeros(len(sel), dtype=np.int64)
            np.cumsum(counts[:-1], out=starts[1:])
            offsets = np.arange(total, dtype=np.int64) - np.repeat(starts, counts)
            comp[np.repeat(roots, counts) + offsets * np.repeat(qq, counts)] = True
    count = int((~comp).sum())
    n = 1
    while 2 * n * n + 2 * n + 1 <= qmax:
        if comp[n] and _is_prime(2 * n * n + 2 * n + 1):
            count += 1
        n += 1
    return count

if __name__ == "__main__":
    print(solve())
