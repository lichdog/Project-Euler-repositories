"""Problem 450: Sum over hypocycloids of Manhattan norms of lattice points with rational sine/cosine parameter.
https://projecteuler.net/problem=450
Approach: Writing R = gp, r = gq with coprime p > 2q, lattice points come from rational points w on the unit circle; the four axis points are summed in closed form over p using phi and coprime-residue sums, and non-axis points force a large denominator, so only small p need explicit enumeration over primitive Pythagorean triples.
"""
from math import gcd, isqrt
import numpy as np


def _mu_phi(limit):
    mu = np.zeros(limit + 1, dtype=np.int64)
    phi = np.arange(limit + 1, dtype=np.int64)
    primes = []
    sieve = bytearray(b"\x01") * (isqrt(limit) + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, isqrt(isqrt(limit)) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    primes = [i for i in range(isqrt(limit) + 1) if sieve[i]]
    block = 1 << 20
    for low in range(1, limit + 1, block):
        high = min(limit, low + block - 1)
        rem = np.arange(low, high + 1, dtype=np.int64)
        block_mu = np.ones(high - low + 1, dtype=np.int64)
        for p in primes:
            start = (low + p - 1) // p * p
            if start > high:
                continue
            idx = slice(start - low, None, p)
            phi[low + (start - low):high + 1:p] -= phi[low + (start - low):high + 1:p] // p
            sub = rem[idx].copy()
            exp = np.ones(len(sub), dtype=np.int64)
            sub //= p
            while True:
                again = sub % p == 0
                if not np.any(again):
                    break
                sub[again] //= p
                exp[again] += 1
            rem[idx] = sub
            block_mu[idx] *= -1
            block_mu[idx] = np.where(exp >= 2, 0, block_mu[idx])
        leftover = rem > 1
        block_mu[leftover] *= -1
        phi_block = phi[low:high + 1]
        phi_block[leftover] -= phi_block[leftover] // rem[leftover]
        if low == 1:
            block_mu[0] = 1
            phi[1] = 1
        mu[low:high + 1] = block_mu
    phi[0] = 0
    return mu, phi


def _axis_total(n, mu, phi):
    # Q(p) = sum of q < p/2 coprime to p, via Mobius over divisors.
    q_sum = np.zeros(n + 1, dtype=np.int64)
    m_vals = np.arange(n + 1, dtype=np.int64)
    tri_half = (m_vals - 1) // 2
    tri_half = tri_half * (tri_half + 1) // 2
    tri_half[0] = 0
    split = isqrt(n)
    for d in range(1, split + 1):
        if mu[d]:
            q_sum[d::d] += int(mu[d]) * d * tri_half[1:n // d + 1]
    for m in range(1, split + 1):
        if tri_half[m] == 0:
            continue
        d_max = n // m
        if d_max <= split:
            continue
        ds = np.arange(split + 1, d_max + 1, dtype=np.int64)
        q_sum[(split + 1) * m::m] += mu[split + 1:d_max + 1] * ds * int(tri_half[m])
    # Axis total = sum_p T(N//p) * (2 p phi(p) - c_p Q(p)).
    p_vals = np.arange(n + 1, dtype=np.int64)
    coeff = np.where(p_vals % 2 == 1, 2, np.where(p_vals % 4 == 0, 0, 4))
    prefix_main = np.cumsum(2 * p_vals * phi)
    prefix_q = np.cumsum(coeff * q_sum)
    total = 0
    left = 3
    while left <= n:
        q = n // left
        right = n // q
        tri = q * (q + 1) // 2
        total += tri * int((prefix_main[right] - prefix_main[left - 1])
                            - (prefix_q[right] - prefix_q[left - 1]))
        left = right + 1
    return total


def _gauss_pow(a, b, e):
    x, y = 1, 0
    for _ in range(e):
        x, y = x * a - y * b, x * b + y * a
    return x, y


def _corrections(n):
    total = 0
    # Non-axis rational points have denominator D >= 5 and contribute
    # only when D^(p-q) <= q N / p, which bounds p <= 15 for N <= 10^6;
    # the loop bound below is derived from that inequality directly.
    p = 3
    while True:
        # Smallest possible exponent ratio: q < p/2, e = p-q > p/2.
        if 5 ** (p // 2) > n:
            break
        for q in range(1, p):
            if 2 * q >= p or gcd(p, q) != 1:
                continue
            e = p - q
            d_max = int((q * n / p) ** (1.0 / e)) + 2
            while (d_max + 1) ** e * p <= q * n:
                d_max += 1
            while d_max ** e * p > q * n:
                d_max -= 1
            if d_max < 5:
                continue
            triples = []
            m = 2
            while m * m < d_max:
                for nn in range(1, m):
                    if gcd(m, nn) == 1 and (m - nn) % 2:
                        d = m * m + nn * nn
                        if d <= d_max:
                            triples.append((m * m - nn * nn, 2 * m * nn, d))
                m += 1
            for a0, b0, d in triples:
                for a_abs, b_abs in ((a0, b0), (b0, a0)):
                    for sa in (1, -1):
                        for sb in (1, -1):
                            a, b = sa * a_abs, sb * b_abs
                            x1, y1 = _gauss_pow(a, b, q)
                            x2, y2 = _gauss_pow(a, -b, e)
                            u_re = e * x1 * d ** (e - q) + q * x2
                            u_im = e * y1 * d ** (e - q) + q * y2
                            g0 = gcd(d ** e, gcd(u_re, u_im))
                            delta = d ** e // g0
                            m_max = n // (p * delta)
                            if m_max:
                                c_val = (abs(u_re) + abs(u_im)) // g0
                                total += c_val * m_max * (m_max + 1) // 2
        p += 1
    return total


def solve(n=10 ** 6):
    mu, phi = _mu_phi(n)
    return _axis_total(n, mu, phi) + _corrections(n)


if __name__ == "__main__":
    print(solve())
