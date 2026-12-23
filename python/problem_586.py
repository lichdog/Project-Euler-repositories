"""Problem 586: Count integers up to 10^15 represented exactly 40 ways by a^2+3ab+b^2 with a>b>0.
https://projecteuler.net/problem=586
Approach: The form is a norm from Q(sqrt(5)). Writing k = x * 5^t * u^2,
where x uses only split primes (1 or 4 mod 5) and u only inert primes
(2 or 3 mod 5), the number of representations is floor(tau(x)/2), and is
zero if an inert prime occurs to an odd power. So tau(x) must be 80 or 81;
x is enumerated by its exponent pattern over split primes, the largest prime
factor being summed in blocks via a split-prime counting table, and the
multiplier 5^t*u^2 is counted from a precomputed list.
"""
import math

import numpy as np


def primes_upto(n):
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((n - i * i) // i + 1)
    return [i for i in range(n + 1) if sieve[i]]


def exponent_patterns(target):
    """Multisets of exponents e_i >= 1 with prod(e_i + 1) = target, descending."""
    result = []

    def rec(remaining, max_e, current):
        if remaining == 1:
            if current:
                result.append(tuple(current))
            return
        for factor in range(2, remaining + 1):
            if remaining % factor:
                continue
            e = factor - 1
            if e > max_e:
                continue
            current.append(e)
            rec(remaining // factor, e, current)
            current.pop()

    rec(target, 10**9, [])
    return result


def integer_root(y, e):
    if e == 1:
        return y
    x = int(round(y ** (1 / e)))
    while (x + 1) ** e <= y:
        x += 1
    while x**e > y:
        x -= 1
    return x


def count_representations(n, r):
    small_split = [11, 19, 29, 31, 41, 59, 61, 71, 79, 89, 101, 109]
    patterns = []
    for target in (2 * r, 2 * r + 1):
        for pattern in exponent_patterns(target):
            smallest = 1
            for p, e in zip(small_split, pattern):
                smallest *= p**e
                if smallest > n:
                    break
            if smallest <= n:
                patterns.append(pattern)
    min_x = min(
        math.prod(p**e for p, e in zip(small_split, pattern)) for pattern in patterns
    )
    y_max = n // min_x

    # Multipliers m = 5^t * u^2 with u composed of inert primes.
    inert = [p for p in primes_upto(int(y_max**0.5) + 1) if p % 5 in (2, 3)]
    inert_numbers = []

    def build_u(i, value):
        if i == len(inert):
            inert_numbers.append(value)
            return
        v = value
        while v * v <= y_max:
            build_u(i + 1, v)
            if v > y_max // inert[i]:
                break
            v *= inert[i]

    build_u(0, 1)
    multipliers = []
    for u in inert_numbers:
        m = u * u
        while m <= y_max:
            multipliers.append(m)
            if m > y_max // 5:
                break
            m *= 5
    multipliers = np.array(sorted(multipliers), dtype=np.int64)

    # Largest split prime that can occur, and a counting table for them.
    cap = 0
    for pattern in patterns:
        if len(pattern) == 1:
            cap = max(cap, integer_root(n, pattern[0]) + 1)
        else:
            cofactor = math.prod(
                p**e for p, e in zip(small_split, pattern[:-1])
            )
            cap = max(cap, integer_root(n // cofactor, pattern[-1]) + 1)
    split = [p for p in primes_upto(cap) if p % 5 in (1, 4)]
    is_split = np.zeros(cap + 1, dtype=np.int64)
    if split:
        is_split[np.array(split)] = 1
    pi_split = np.cumsum(is_split)

    total = 0
    for pattern in patterns:
        k = len(pattern)

        def rec(i, start, x0, remaining):
            nonlocal total
            if i == k - 1:
                e = remaining[0]
                prev = split[start - 1] if start > 0 else 0
                # Sum over multipliers m of split primes p > prev with
                # x0 * p^e * m <= n.
                limits = n // (x0 * multipliers)
                if e == 1:
                    bounds = limits
                elif e == 2:
                    bounds = np.sqrt(limits.astype(np.float64)).astype(np.int64)
                    bounds = np.minimum(bounds, cap)
                    while True:
                        too_low = (bounds + 1) * (bounds + 1) <= limits
                        if not too_low.any():
                            break
                        bounds[too_low] += 1
                    while True:
                        too_high = bounds * bounds > limits
                        if not too_high.any():
                            break
                        bounds[too_high] -= 1
                else:
                    bounds = np.array(
                        [integer_root(int(y), e) for y in limits], dtype=np.int64
                    )
                bounds = np.minimum(bounds, cap)
                counts = pi_split[bounds] - pi_split[prev]
                total += int(counts[counts > 0].sum())
                return
            remaining_sum = sum(remaining)
            for idx in range(start, len(split)):
                p = split[idx]
                if x0 * p**remaining_sum > n:
                    break
                for e in sorted(set(remaining)):
                    rest = list(remaining)
                    rest.remove(e)
                    rec(i + 1, idx + 1, x0 * p**e, tuple(rest))

        rec(0, 0, 1, pattern)
    return total


def solve():
    return count_representations(10**15, 40)


if __name__ == "__main__":
    print(solve())
