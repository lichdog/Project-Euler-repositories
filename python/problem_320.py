"""Problem 320: Sum of N(i) for i = 10..10^6 modulo 10^18, where N(i) is least n with (i!)^1234567890 dividing n!. https://projecteuler.net/problem=320
Approach: By Legendre's formula the binding prime for each i is one minimising the base-p digit sum of i, since the next-best prime loses a multiple of 1234567890 while the correction term is far smaller.  Digit sums for small primes and the best large-prime candidate for each quotient are evaluated for all i with NumPy, and the exact correction for each binding prime is then found from the digit sum of the resulting n.
Answer: 278157919195482643
"""
import numpy as np

K = 1234567890

def solve(limit=1000000):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(limit ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = False
    primes = np.flatnonzero(sieve)
    pos = np.searchsorted(primes, np.arange(limit + 1), side="right") - 1
    prev_prime = np.where(pos >= 0, primes[np.maximum(pos, 0)], 0).astype(np.int64)
    ii = np.arange(limit + 1, dtype=np.int64)
    best = np.full(limit + 1, 100, dtype=np.int64)
    small = [int(p) for p in primes if p <= 1000]

    def digit_sum_small(p):
        # Base-p digit sums of 0..limit.
        high_size = limit // p + 1
        high = np.zeros(high_size, dtype=np.int64)
        arr = np.arange(high_size, dtype=np.int64)
        shift = 1
        while shift < high_size:
            high += (arr // shift) % p
            if shift > high_size // p:
                break
            shift *= p
        return (ii % p) + high[ii // p]

    for p in small:
        np.minimum(best, digit_sum_small(p), out=best)

    # Large primes p > 1000: with a = i//p <= 20 (a larger a cannot beat
    # the base-2 digit sum), the digit sum is a + (i - a*p), minimised
    # for fixed a by the largest prime p <= i/a.
    candidates = []
    for a in range(1, 21):
        p = prev_prime[ii // a]
        valid = (p > 1000) & (p * (a + 1) > ii)
        s = np.where(valid, a + ii - a * p, 100)
        candidates.append((p, s, valid))
        np.minimum(best, s, out=best)

    max_delta = np.zeros(limit + 1, dtype=np.int64)

    def update_delta(idxs, p_values):
        # For binding prime p, N = M + d where M = K*(i-best), d is the
        # least positive residue making M+d a multiple of p with
        # d >= digit_sum_p(M+d); increase d by p until this holds.
        if len(idxs) == 0:
            return
        base = K * (ii[idxs] - best[idxs])
        residue = (-base) % p_values
        d = np.where(residue == 0, p_values, residue).astype(np.int64)
        active = np.arange(len(idxs))
        while len(active):
            n = base[active] + d[active]
            pa = p_values[active]
            x = n.copy()
            digit_sum = np.zeros(len(n), dtype=np.int64)
            while np.any(x):
                digit_sum += x % pa
                x //= pa
            bad = d[active] < digit_sum
            if not np.any(bad):
                break
            d[active[bad]] += pa[bad]
            active = active[bad]
        np.maximum.at(max_delta, idxs, d)

    for p in small:
        idxs = np.flatnonzero(digit_sum_small(p) == best)
        # Digit sums in base p via a block table are faster than the
        # generic loop above when p is small; the generic loop is kept
        # for uniformity and is still fast enough here.
        update_delta(idxs, np.full(len(idxs), p, dtype=np.int64))
    for p, s, valid in candidates:
        idxs = np.flatnonzero(valid & (s == best))
        update_delta(idxs, p[idxs])

    values = K * (ii - best) + max_delta
    return int(np.sum(values[10:limit + 1], dtype=object) % 10 ** 18)

if __name__ == "__main__":
    print(solve())
