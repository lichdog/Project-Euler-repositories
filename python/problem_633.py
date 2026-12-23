"""Problem 633: Limiting density of integers with 7 square prime factors.
https://projecteuler.net/problem=633
Approach: The events p^2 | n have densities 1/p^2 and are asymptotically
independent, so the limiting densities are the coefficients of
prod_p (1 - 1/p^2 + z/p^2).  Writing e_j for the elementary symmetric sums
of {1/p^2}, the density for k is sum_{j>=k} (-1)^(j-k) C(j, k) e_j.
The e_j up to j = 20 come from Newton's identities applied to the power
sums s_t = sum_p p^(-2t), evaluated over primes up to 10^8 with numpy;
the omitted tails are far below the five significant digits required.
"""
from math import comb

import numpy as np
from mpmath import mp, mpf

mp.dps = 40


def densities(k_max=7, j_max=20, prime_limit=10**8):
    # Sieve primes up to prime_limit (odd only).
    half = prime_limit // 2
    is_comp = bytearray(half)
    i = 3
    while i * i <= prime_limit:
        if not is_comp[i // 2]:
            step = i
            start = i * i // 2
            is_comp[start::step] = b"\x01" * ((half - 1 - start) // step + 1)
        i += 2
    primes = np.empty(6000000, dtype=np.float64)
    count = 0
    primes[count] = 2.0
    count += 1
    idx = np.nonzero(np.frombuffer(is_comp, dtype=np.uint8) == 0)[0]
    # idx corresponds to odd numbers 2*idx+1; drop idx=0 (number 1).
    odd_primes = (2 * idx[1:] + 1).astype(np.float64)
    primes[count : count + len(odd_primes)] = odd_primes
    count += len(odd_primes)
    primes = primes[:count]
    # Power sums s_t = sum_p p^(-2t), t = 1..j_max, in long double.
    inv_sq = (1.0 / (primes.astype(np.longdouble) ** 2))
    power = np.ones_like(inv_sq)
    s = [mpf(0)] * (j_max + 1)
    for t in range(1, j_max + 1):
        power = power * inv_sq
        s[t] = mpf(str(float(power.sum(dtype=np.longdouble))))
    # Newton's identities: e_j = (1/j) sum_{t=1}^j (-1)^(t-1) e_{j-t} s_t.
    e = [mpf(0)] * (j_max + 1)
    e[0] = mpf(1)
    for j in range(1, j_max + 1):
        total = mpf(0)
        for t in range(1, j + 1):
            term = e[j - t] * s[t]
            total += term if t % 2 == 1 else -term
        e[j] = total / j
    result = []
    for k in range(k_max + 1):
        total = mpf(0)
        for j in range(k, j_max + 1):
            term = comb(j, k) * e[j]
            total += term if (j - k) % 2 == 0 else -term
        result.append(total)
    return result


def solve():
    c7 = densities()[7]
    # Format in scientific notation with 5 significant digits, e.g. 1.2346e-4.
    text = mp.nstr(c7, 5, strip_zeros=False)
    # mp.nstr may use 'e-05' style; normalise exponent without leading zero.
    if "e" in text:
        mantissa, exponent = text.split("e")
        text = f"{mantissa}e{int(exponent)}"
    return text


if __name__ == "__main__":
    print(solve())
