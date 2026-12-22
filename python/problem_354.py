"""Problem 354: Count honeycomb distances attained by exactly 450 cells.
https://projecteuler.net/problem=354
Approach: Squared distances are 3 times values of x^2+xy+y^2.  The number of
representations is 6 times a multiplicative divisor difference, which forces
the exponent patterns of primes 1 mod 3; the remaining factor is enumerated
as 3^a times a square built from primes 2 mod 3 and counted by bisection,
with the last core prime summed over in vectorised blocks.
"""
import bisect
import math

import numpy as np


def _primes_upto(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = False
    return np.flatnonzero(sieve)


def solve(limit_l=5 * 10 ** 11, target=450):
    xmax = limit_l * limit_l // 3
    assert target % 6 == 0
    need = target // 6

    # Exponent patterns: prod (e_i + 1) = need, e_i for distinct primes
    # p_i = 1 (mod 3), sorted descending.
    patterns = []

    def gen(rem, min_factor, current):
        if rem == 1:
            if current:
                patterns.append(tuple(sorted((f - 1 for f in current), reverse=True)))
            return
        f = min_factor
        while f * f <= rem:
            if rem % f == 0:
                current.append(f)
                gen(rem // f, f, current)
                current.pop()
            f += 1
        if rem >= min_factor:
            current.append(rem)
            patterns.append(tuple(sorted((x - 1 for x in current), reverse=True)))
            current.pop()

    gen(need, 2, [])
    patterns = sorted(set(patterns))

    # Smallest possible core, to bound the multiplier list.
    small_primes = [7, 13, 19, 31, 37, 43, 61, 73, 79, 97]
    min_core = min(
        math.prod(p ** e for p, e in zip(small_primes, pat)) for pat in patterns
    )
    max_mult = xmax // min_core

    # Primes 1 mod 3 up to the largest value the last core prime can take.
    # That is bounded by sqrt(xmax / 7^4 / 13^4) in the main pattern; use a
    # safe bound from the smallest exponents of the other core primes.
    p_limit = 100
    for pat in patterns:
        head_core = math.prod(p ** e for p, e in zip(small_primes, pat[:-1])) if len(pat) > 1 else 1
        p_limit = max(p_limit, int((xmax // head_core) ** (1.0 / pat[-1])) + 100)
    # For patterns whose last exponent is 2, p can be as large as
    # sqrt(xmax) / (product of the other core primes^(e/2)); the bound
    # below covers the actual patterns for need = 75 and smaller tests.
    primes = _primes_upto(p_limit)
    primes_1mod3 = primes[primes % 3 == 1].astype(np.int64)

    # Multipliers 3^a * t^2, all prime factors of t congruent to 2 mod 3.
    t_limit = int(math.isqrt(max_mult)) + 1
    bad = bytearray(t_limit + 1)
    for p in primes:
        p = int(p)
        if p > t_limit:
            break
        if p % 3 == 1 or p == 3:
            bad[p::p] = b"\x01" * ((t_limit - p) // p + 1)
    multipliers = []
    for t in range(1, t_limit + 1):
        if bad[t]:
            continue
        val = t * t
        while val <= max_mult:
            multipliers.append(val)
            if val > max_mult // 3:
                break
            val *= 3
    multipliers = np.array(sorted(multipliers), dtype=np.int64)

    total = 0
    for pat in patterns:
        exps = list(pat)
        last_e = exps[-1]
        head_exps = exps[:-1]

        def rec(idx, start, core, used):
            nonlocal total
            if idx == len(head_exps):
                # Sum over the last prime p (1 mod 3, not used) of the
                # number of multipliers <= xmax / (core * p^last_e).
                ymax = xmax // core
                p_max = int(round(ymax ** (1.0 / last_e))) + 2
                while (p_max + 1) ** last_e <= ymax:
                    p_max += 1
                while p_max ** last_e > ymax:
                    p_max -= 1
                cnt = int(np.searchsorted(primes_1mod3, p_max, side="right"))
                lo_idx = start if head_exps and head_exps[-1] == last_e else 0
                if cnt <= lo_idx:
                    return
                p_vals = primes_1mod3[lo_idx:cnt]
                z = ymax // (p_vals ** last_e)
                total += int(np.searchsorted(multipliers, z, side="right").sum())
                # Remove the used primes if they were included.
                for pi_used in used:
                    p = int(primes_1mod3[pi_used])
                    if lo_idx <= pi_used < cnt:
                        total -= int(np.searchsorted(
                            multipliers, ymax // p ** last_e, side="right"))
                return
            e = head_exps[idx]
            for pi in range(len(primes_1mod3)):
                p = int(primes_1mod3[pi])
                if p ** e > xmax // core:
                    break
                if pi in used:
                    continue
                if idx > 0 and head_exps[idx - 1] == e and pi < start:
                    continue
                used.add(pi)
                rec(idx + 1, pi + 1, core * p ** e, used)
                used.discard(pi)

        if head_exps:
            rec(0, 0, 1, set())
        else:
            # Single exponent pattern: sum over its prime directly.
            rec(0, 0, 1, set())
    return total


if __name__ == "__main__":
    print(solve())
