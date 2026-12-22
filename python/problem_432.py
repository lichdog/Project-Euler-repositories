"""Problem 432: Last nine digits of sum_{i<=10^11} phi(510510 i).
https://projecteuler.net/problem=432
Approach: phi(510510 i) = phi(510510) g(i) where g = id * a with a(d) = mu(d) for d coprime to 510510 and 0 otherwise; grouping the resulting Dirichlet sum by quotient needs prefix sums of a, obtained by a segmented sieve plus a Du Jiao recursion whose smooth-number term is enumerated directly.
"""
import numpy as np

MOD = 10 ** 9
N0 = 510510
PRIMES_N0 = (2, 3, 5, 7, 11, 13, 17)


def _small_primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(limit + 1) if sieve[i]]


def _prefix_a(limit):
    """A(x) = sum_{d<=x, gcd(d, N0)=1} mu(d) for all x <= limit."""
    prefix = np.zeros(limit + 1, dtype=np.int64)
    primes = _small_primes(int(limit ** 0.5) + 1)
    block = 1 << 20
    running = 0
    for low in range(1, limit + 1, block):
        high = min(limit, low + block - 1)
        rem = np.arange(low, high + 1, dtype=np.int64)
        mu = np.ones(high - low + 1, dtype=np.int64)
        squarefree = np.ones(high - low + 1, dtype=bool)
        for p in primes:
            start = (low + p - 1) // p * p
            if start > high:
                continue
            idx = slice(start - low, None, p)
            rem[idx] //= p
            mu[idx] *= -1
            again = rem[idx] % p == 0
            if np.any(again):
                positions = np.flatnonzero(again) * p + (start - low)
                squarefree[positions] = False
        mu[rem > 1] *= -1
        mu[~squarefree] = 0
        for p in PRIMES_N0:
            start = (low + p - 1) // p * p
            if start <= high:
                mu[start - low::p] = 0
        block_prefix = np.cumsum(mu) + running
        prefix[low:high + 1] = block_prefix
        running = int(block_prefix[-1])
    return prefix


def _smooth_numbers(limit):
    values = []

    def recurse(idx, current):
        if idx == len(PRIMES_N0):
            values.append(current)
            return
        value = current
        while value <= limit:
            recurse(idx + 1, value)
            if value > limit // PRIMES_N0[idx]:
                break
            value *= PRIMES_N0[idx]

    recurse(0, 1)
    return np.array(sorted(values), dtype=np.int64)


def _large_a(m, limit, prefix, smooth):
    """A(m // i) for i = 1..m//limit, by Du Jiao recursion.

    sum_{k<=x} A(x/k) counts N0-smooth numbers <= x, since a * 1 is the
    indicator of integers whose prime factors all divide N0.
    """
    count = m // limit
    large = np.zeros(count + 2, dtype=np.int64)
    for i in range(count, 0, -1):
        x = m // i
        root = int(x ** 0.5)
        q_values = np.unique(np.concatenate([
            np.arange(1, root + 1, dtype=np.int64),
            x // np.arange(2, root + 1, dtype=np.int64),
        ]))
        q_values = q_values[q_values <= x // 2]
        coeff = x // q_values - x // (q_values + 1)
        a_q = np.empty(len(q_values), dtype=np.int64)
        small = q_values <= limit
        a_q[small] = prefix[q_values[small]]
        if np.any(~small):
            a_q[~small] = large[m // q_values[~small]]
        smooth_count = int(np.searchsorted(smooth, x, side="right"))
        large[i] = smooth_count - int(np.sum(coeff * a_q))
    return large


def _g_sum(m):
    limit = min(30_000_000, m)
    prefix = _prefix_a(limit)
    smooth = _smooth_numbers(m)
    large = _large_a(m, limit, prefix, smooth) if m > limit else None

    def a_value(x, q_hint=None):
        if x <= limit:
            return int(prefix[x])
        # x = m // q_hint in the grouping below
        return int(large[q_hint])

    total = 0
    left = 1
    a_left_minus_1 = 0
    while left <= m:
        q = m // left
        right = m // q
        a_right = a_value(right, q)
        diff = a_right - a_left_minus_1
        a_left_minus_1 = a_right
        # Triangular number q(q+1)/2 modulo MOD, halving before reducing.
        if q % 2 == 0:
            tri = (q // 2 % MOD) * ((q + 1) % MOD) % MOD
        else:
            tri = (q % MOD) * ((q + 1) // 2 % MOD) % MOD
        total = (total + diff % MOD * tri) % MOD
        left = right + 1
    return total


def solve(m=10 ** 11):
    phi_n0 = N0
    for p in PRIMES_N0:
        phi_n0 = phi_n0 // p * (p - 1)
    return phi_n0 % MOD * _g_sum(m) % MOD


if __name__ == "__main__":
    print(f"{solve():09d}")
