"""Problem 483: Average squared permutation order for permutations of length 350, to ten significant digits.
https://projecteuler.net/problem=483
Approach: Track, for each exponent profile of the small primes, the total weight of cycle sets whose least common multiple is at least that profile; smooth cycle lengths use the exponential-formula recurrence and primes at least 23 are grouped by their cofactor cycles, all with NumPy.
"""
import math
from collections import defaultdict

import numpy as np

SMALL = [2, 3, 5, 7, 11, 13, 17, 19]


def expvec(value):
    result = []
    for p in SMALL:
        e = 0
        while value % p == 0:
            value //= p
            e += 1
        result.append(e)
    return tuple(result), value


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def transform_tail(array, v):
    """Replace slices 1..v_i along each profile axis by slice 0."""
    result = array.copy()
    for axis, vi in enumerate(v):
        if vi:
            moved = np.moveaxis(result, axis, 0)
            moved[1 : vi + 1] = moved[0]
            result = np.moveaxis(moved, 0, axis)
    return result


def transform_tail_all(array, v):
    """transform_tail applied to every k slice of array."""
    result = array.copy()
    for axis, vi in enumerate(v):
        if vi:
            moved = np.moveaxis(result, axis + 1, 1)
            moved[:, 1 : vi + 1] = moved[:, 0:1]
            result = np.moveaxis(moved, 1, axis + 1)
    return result


def g(n):
    caps = []
    for p in SMALL:
        e = 0
        value = 1
        while value * p <= n:
            value *= p
            e += 1
        caps.append(e)
    dims = tuple(c + 1 for c in caps)
    A = np.zeros((n + 1,) + dims, dtype=np.float64)
    A[0][(0,) * len(SMALL)] = 1.0

    smooth = []
    for length in range(1, n + 1):
        v, rem = expvec(length)
        if rem == 1:
            smooth.append((length, v))
    for k in range(1, n + 1):
        total = np.zeros(dims, dtype=np.float64)
        for length, v in smooth:
            if length > k:
                break
            total += transform_tail(A[k - length], v)
        A[k] = total / k

    for p in primes_upto(n):
        if p < 23:
            continue
        umax = n // p
        options = defaultdict(float)

        def rec(c, u_used, s, weight):
            if c > umax:
                if u_used:
                    options[(p * u_used, s)] += p * p * weight
                return
            v_c, _ = expvec(c)
            m = 0
            while u_used + m * c <= umax:
                if m == 0:
                    rec(c + 1, u_used, s, weight)
                else:
                    s_new = tuple(max(s[i], v_c[i]) for i in range(len(SMALL)))
                    rec(
                        c + 1,
                        u_used + m * c,
                        s_new,
                        weight * (1.0 / (p * c)) ** m / math.factorial(m),
                    )
                m += 1

        rec(1, 0, (0,) * len(SMALL), 1.0)
        by_s = defaultdict(list)
        for (t, s), weight in options.items():
            by_s[s].append((t, weight))
        A_old = A.copy()
        for s, t_weights in by_s.items():
            transformed = transform_tail_all(A_old, s) if any(s) else A_old
            for t, weight in t_weights:
                A[t:] += weight * transformed[:-t]

    grids = np.indices(dims).reshape(len(SMALL), -1)
    delta_w = np.ones(grids.shape[1], dtype=np.float64)
    for i, p in enumerate(SMALL):
        e = grids[i]
        factor = np.ones_like(delta_w)
        mask = e >= 1
        factor[mask] = (p * p - 1) * np.power(float(p), 2 * e[mask] - 2)
        delta_w *= factor
    return float(np.sum(A[n].ravel() * delta_w))


def solve():
    value = g(350)
    mantissa, exponent = f"{value:.9e}".split("e")
    return f"{mantissa}e{int(exponent)}"


if __name__ == "__main__":
    print(solve())
