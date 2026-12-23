"""Problem 526: h(10^16), the maximum sum of largest prime factors of nine consecutive integers.
https://projecteuler.net/problem=526
Approach: Write k+i = d_i * f(k+i).  Modulo 2^4*3^3*5^2*7*11*13 the small-prime part of each d_i is forced by the residue of k, giving an upper-bound coefficient sum 1/d_i; the maximum coefficient 12503/2520 is attained only for two residue classes modulo 2520, with cofactor patterns (1,24,1,2,315,4,1,6,1) and its reverse.  Those classes are searched downwards from 10^16 by sieving the eight non-middle prime quotients, in doubling batches, until every unsearched k is provably too small to beat the best candidate found; a residue-coefficient check and a loss bound for composite quotients rule out everything else.
"""
import math
import os
import random
from fractions import Fraction
from multiprocessing import Pool

import numpy as np

# (residue of k modulo 2520, forced small cofactors d_0..d_8)
_PATTERNS = [
    (311, [1, 24, 1, 2, 315, 4, 1, 6, 1]),
    (2201, [1, 6, 1, 4, 315, 2, 1, 24, 1]),
]
_C_MAX = Fraction(12503, 2520)
_PRIME_POWERS = [(2, 4), (3, 3), (5, 2), (7, 1), (11, 1), (13, 1)]


def _primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i in range(2, limit + 1) if sieve[i]]


_PRIMES = _primes_upto(1000)


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2^64."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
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


def _is_probable_prime(n):
    """Two-base Miller-Rabin screen; survivors are verified exactly."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3):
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


def _largest_prime_factor(n):
    if n == 1:
        return 1
    if _is_prime(n):
        return n
    rng = random.Random(n)

    def rho(m):
        if m % 2 == 0:
            return 2
        while True:
            x = rng.randrange(m)
            c = rng.randrange(1, m)
            y, d = x, 1
            while d == 1:
                x = (x * x + c) % m
                y = (y * y + c) % m
                y = (y * y + c) % m
                d = math.gcd(abs(x - y), m)
            if d != m:
                return d

    d = rho(n)
    return max(_largest_prime_factor(d), _largest_prime_factor(n // d))


def _g_value(k):
    return sum(_largest_prime_factor(k + i) for i in range(9))


def _search_chunk(task):
    """Best g(k) in one chunk of a pattern class, over k whose eight
    non-middle quotients (k+i)/d_i are all prime."""
    n, pattern_index, start, length = task
    residue, cofactors = _PATTERNS[pattern_index]
    k0 = n - ((n - residue) % 2520)
    forms = [i for i in range(9) if i != 4]
    # Quotient for offset i at parameter t is A_i - B_i*t.
    A = [(k0 + i) // cofactors[i] for i in range(9)]
    B = [2520 // cofactors[i] for i in range(9)]

    alive = bytearray(b"\x01") * length
    for p in _PRIMES:
        if p > 50:
            break
        roots = set()
        for i in forms:
            if B[i] % p == 0:
                continue
            roots.add(((A[i] - B[i] * start) % p) * pow(B[i], -1, p) % p)
        for root in roots:
            if root < length:
                alive[root::p] = b"\x00" * (((length - 1 - root) // p) + 1)
    candidates = np.flatnonzero(np.frombuffer(alive, dtype=np.uint8)).astype(
        np.int64
    )
    del alive
    for p in _PRIMES:
        if p <= 50:
            continue
        if len(candidates) == 0:
            break
        roots = []
        for i in forms:
            if B[i] % p == 0:
                continue
            roots.append(((A[i] - B[i] * start) % p) * pow(B[i], -1, p) % p)
        if not roots:
            continue
        lookup = np.zeros(p, dtype=bool)
        lookup[roots] = True
        candidates = candidates[~lookup[candidates % p]]

    best_g, best_k = 0, None
    for j in candidates.tolist():
        k = k0 - 2520 * (start + j)
        if k < 2:
            continue
        quotients = [(k + i) // cofactors[i] for i in forms]
        if all(_is_probable_prime(q) for q in quotients) and all(
            _is_prime(q) for q in quotients
        ):
            g = _g_value(k)
            if g > best_g:
                best_g, best_k = g, k
    return best_g, best_k


def _forced_cofactor(x):
    """Product of p^min(v_p(x), e) over the prime powers in the modulus."""
    result = 1
    for p, e in _PRIME_POWERS:
        v = 0
        while v < e and x % p == 0:
            x //= p
            v += 1
        result *= p**v
    return result


def _verify_residue_bound(n, best_g):
    """Check every residue class whose coefficient bound could beat best_g
    lies in one of the two searched pattern classes."""
    modulus = 1
    for p, e in _PRIME_POWERS:
        modulus *= p**e
    d_min = np.ones(modulus, dtype=np.int64)
    for p, e in _PRIME_POWERS:
        q = p**e
        factor = np.empty(q, dtype=np.int64)
        for x in range(q):
            if x == 0:
                factor[x] = q
            else:
                v, y = 0, x
                while v < e and y % p == 0:
                    y //= p
                    v += 1
                factor[x] = p**v
        d_min *= np.tile(factor, modulus // q)
    reciprocals = 1.0 / d_min
    extended = np.concatenate([reciprocals, reciprocals[:8]])
    cumulative = np.concatenate([[0.0], np.cumsum(extended)])
    coefficients = cumulative[9 : 9 + modulus] - cumulative[:modulus]
    threshold = Fraction(best_g, n + 8)
    # Exact-check every residue that could plausibly exceed the threshold.
    near = np.flatnonzero(coefficients > float(threshold) - 1e-7)
    pattern_residues = {residue for residue, _ in _PATTERNS}
    for r in near.tolist():
        exact = sum(
            Fraction(1, _forced_cofactor(r + i)) for i in range(9)
        )
        if exact > threshold and r % 2520 not in pattern_residues:
            return False
    return True


def solve(n=10**16):
    best_g = 0
    searched_t = 0
    batch = 20_000_000
    chunk = 20_000_000
    with Pool(processes=min(4, os.cpu_count() or 1)) as pool:
        while True:
            tasks = []
            for pattern_index in range(len(_PATTERNS)):
                start = searched_t
                while start < searched_t + batch:
                    length = min(chunk, searched_t + batch - start)
                    tasks.append((n, pattern_index, start, length))
                    start += length
            for g, _k in pool.imap_unordered(_search_chunk, tasks):
                best_g = max(best_g, g)
            searched_t += batch
            batch *= 2
            if best_g:
                # Unsearched pattern-class k are at most n - 2520*searched_t;
                # they cannot beat best_g once the coefficient bound there
                # is at most best_g.
                t_needed = math.ceil((n + 8 - Fraction(best_g, 1) / _C_MAX) / 2520)
                if searched_t >= t_needed:
                    break
            if searched_t > n // 2520:
                break
    # A pattern-class k with a composite non-middle quotient loses at
    # least k/48 against the coefficient bound, so it cannot beat best_g.
    assert _C_MAX * (n + 8) - Fraction(n, 48) <= best_g
    assert _verify_residue_bound(n, best_g)
    return best_g


if __name__ == "__main__":
    print(solve())
