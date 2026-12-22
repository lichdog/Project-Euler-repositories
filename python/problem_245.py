"""Problem 245: Sum composite n up to 2*10^11 whose coresilience (n-phi(n))/(n-1) is a unit fraction.
Approach: Writing the coresilience as 1/k forces n odd and squarefree, k even, and k below the smallest prime factor of n. Split by the number of prime factors: for two, (p-k)(q-k)=k^2-k+1 and the values k^2-k+1 are factored segmentwise; for three, solve for the largest prime and scan the rest with NumPy; for four or more, build squarefree prefixes with phi(m)/m>1/2 in NumPy arrays and solve for the final prime.
Answer: 288084712410001
"""
import math

import numpy as np

LIMIT = 200_000_000_000

def _primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return sieve, [i for i in range(limit + 1) if sieve[i]]

def _is_prime(n):
    # Deterministic Miller-Rabin for n < 2.15*10^12.
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11):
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

def _sqrt_mod(n, p):
    """Square root of n modulo prime p, or None (Tonelli-Shanks)."""
    n %= p
    if n == 0:
        return 0
    if pow(n, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(n, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    c = pow(z, q, p)
    x = pow(n, (q + 1) // 2, p)
    t = pow(n, q, p)
    m = s
    while t != 1:
        i, tt = 1, t * t % p
        while tt != 1:
            tt = tt * tt % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        x = x * b % p
        c = b * b % p
        t = t * c % p
        m = i
    return x

def _semiprime_part():
    k_max = math.isqrt(LIMIT)
    sieve, primes = _primes_upto(900_000)
    ks = list(range(2, k_max, 2))
    values = [k * k - k + 1 for k in ks]
    factors = [[] for _ in ks]
    # Prime divisors of k^2-k+1 are 3 or 1 mod 6; find the k classes
    # they divide from the roots of k^2-k+1 = 0 modulo ell.
    for ell in primes:
        if ell > k_max:
            break
        if ell != 3 and ell % 6 != 1:
            continue
        root = _sqrt_mod(-3, ell)
        if root is None:
            continue
        inverse_two = (ell + 1) // 2
        for residue in {((1 + root) * inverse_two) % ell,
                        ((1 - root) * inverse_two) % ell}:
            k = residue
            if k % 2:
                k += ell
            if k < 2:
                k += 2 * ell
            while k < k_max:
                index = k // 2 - 1
                value = values[index]
                if value % ell == 0:
                    exponent = 0
                    while value % ell == 0:
                        value //= ell
                        exponent += 1
                    values[index] = value
                    factors[index].append((ell, exponent))
                k += 2 * ell
    total = 0
    for index, k in enumerate(ks):
        factor_list = factors[index]
        if values[index] > 1:
            factor_list.append((values[index], 1))
        value = k * k - k + 1
        divisors = [1]
        for prime, exponent in factor_list:
            divisors = [d * prime ** i for d in divisors
                        for i in range(exponent + 1)]
        for a in divisors:
            if a * a >= value:
                continue
            p = k + a
            if p >= len(sieve) or not sieve[p]:
                continue
            q = k + value // a
            if p * q <= LIMIT and _is_prime(q):
                total += p * q
    return total

def _three_prime_part(prime_array):
    total = 0
    for p in prime_array.tolist():
        if p ** 3 >= LIMIT:
            break
        q_max = math.isqrt(LIMIT // p)
        qs = prime_array[(prime_array > p) & (prime_array <= q_max)]
        if len(qs) == 0:
            continue
        # Even k below p, with positive denominator in the formula for
        # r and with r > q.
        k_max = np.minimum(p - 1, (p * qs - 1) // (p + qs - 1))
        k_min = (p * qs * qs - 1) // (qs * qs + 2 * p * qs - 2 * qs - p + 1) + 1
        k_min = np.maximum(k_min, 2)
        k_min += k_min % 2
        k_max -= k_max % 2
        widths = np.where(k_max >= k_min, (k_max - k_min) // 2 + 1, 0)
        width = int(widths.sum())
        if width == 0:
            continue
        q_rep = np.repeat(qs, widths)
        offsets = np.arange(width) - np.repeat(np.cumsum(widths) - widths, widths)
        k_arr = np.repeat(k_min, widths) + 2 * offsets
        pq = p * q_rep
        denominator = pq - k_arr * (p + q_rep - 1)
        numerator = k_arr * (pq - p - q_rep + 1) + 1
        mask = (denominator > 0) & (numerator % denominator == 0)
        if not mask.any():
            continue
        r = np.zeros_like(numerator)
        r[mask] = numerator[mask] // denominator[mask]
        mask &= (r > q_rep) & (r <= LIMIT // pq)
        for q, r_value in zip(q_rep[mask].tolist(), r[mask].tolist()):
            if _is_prime(r_value):
                total += p * q * r_value
    return total

def _many_prime_part(prime_array, pi, pi_limit):
    total = 0
    for p in prime_array.tolist():
        if p ** 4 >= LIMIT:
            break
        # Triple prefixes p<q<r with phi(m)/m>1/2 and room for a
        # larger final prime.
        q_max = int(round((LIMIT / p) ** (1 / 3))) + 2
        qs = prime_array[(prime_array > p) & (prime_array <= q_max)]
        if len(qs) == 0:
            continue
        numerator = 2 * (p - 1) * (qs - 1)
        denominator = numerator - p * qs
        valid = denominator > 0
        qs, numerator, denominator = qs[valid], numerator[valid], denominator[valid]
        r_min = np.maximum(qs + 1, numerator // denominator + 1)
        r_max = np.sqrt((LIMIT - 1) // (p * qs)).astype(np.int64) + 1
        starts = pi[np.minimum(r_min - 1, pi_limit)]
        widths = np.maximum(pi[np.minimum(r_max, pi_limit)] - starts, 0)
        width = int(widths.sum())
        if width == 0:
            continue
        q_rep = np.repeat(qs, widths)
        offsets = np.arange(width) - np.repeat(np.cumsum(widths) - widths, widths)
        last = prime_array[np.repeat(starts, widths) + offsets]
        m = p * q_rep * last
        phi = (p - 1) * (q_rep - 1) * (last - 1)
        while len(m):
            # Final prime s = (k*phi(m)+1) / (m - k*(m-phi(m))).
            gap = m - phi
            for k in range(2, p, 2):
                d = m - k * gap
                mask = d > 0
                if not mask.any():
                    continue
                mm, dd, ll = m[mask], d[mask], last[mask]
                num = k * phi[mask] + 1
                divisible = num % dd == 0
                if not divisible.any():
                    continue
                mm, ll = mm[divisible], ll[divisible]
                s = num[divisible] // dd[divisible]
                ok = (s > ll) & (s <= LIMIT // mm)
                for m_value, s_value in zip(mm[ok].tolist(), s[ok].tolist()):
                    if _is_prime(s_value):
                        total += m_value * s_value
            # Extend the prefix by one more prime, keeping
            # phi(m)/m>1/2 and room for a final prime.
            t_min = np.maximum(last + 1, (2 * phi) // (2 * phi - m) + 1)
            t_max = np.sqrt((LIMIT - 1) // m).astype(np.int64) + 1
            starts = pi[np.minimum(t_min - 1, pi_limit)]
            widths = np.maximum(pi[np.minimum(t_max, pi_limit)] - starts, 0)
            width = int(widths.sum())
            if width == 0:
                break
            offsets = np.arange(width) - np.repeat(
                np.cumsum(widths) - widths, widths)
            t = prime_array[np.repeat(starts, widths) + offsets]
            phi = np.repeat(phi, widths) * (t - 1)
            m = np.repeat(m, widths) * t
            last = t
    return total

def solve():
    pi_limit = 300_000
    sieve, primes = _primes_upto(pi_limit)
    prime_array = np.array(primes, dtype=np.int64)
    pi = np.zeros(pi_limit + 1, dtype=np.int64)
    pi[1:] = np.cumsum(np.frombuffer(sieve, dtype=np.uint8)[1:])
    return (_semiprime_part()
            + _three_prime_part(prime_array)
            + _many_prime_part(prime_array, pi, pi_limit))

if __name__ == "__main__":
    print(solve())
