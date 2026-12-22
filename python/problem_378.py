"""Problem 378: Last 18 digits of the number of decreasing triples in the
divisor counts of the first 60,000,000 triangular numbers.
https://projecteuler.net/problem=378
Approach: For a triangular number T(n) the two coprime factors in
n(n+1)/2 give dT(n) as a product of two ordinary divisor counts, which
are sieved in dyadic blocks.  Compress the dT values to small codes.
For each position j let L_j be the number of earlier codes greater
than code_j and R_j the number of later codes smaller than code_j;
the triple count is sum_j L_j R_j.  L and R are built hierarchically:
contributions from earlier/later blocks of 10^6 positions, from
earlier/later sub-blocks of 32 positions inside a block (via frequency
tables over codes), and from inside a sub-block by direct comparison.
Products are summed exactly by splitting L and R into 15-bit halves.
"""
import numpy as np


def _divisor_counts(limit):
    """d(k) for k <= limit, using smallest prime factors in blocks."""
    root = int(limit ** 0.5) + 1
    sieve = np.ones(root + 1, bool)
    sieve[:2] = False
    for i in range(2, root + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    primes = np.flatnonzero(sieve)[::-1]
    d = np.zeros(limit + 1, dtype=np.int32)
    d[1] = 1
    lo = 2
    while lo <= limit:
        hi = min(lo * 2, limit + 1)
        for start in range(lo, hi, 2_000_000):
            end = min(start + 2_000_000, hi)
            n = np.arange(start, end, dtype=np.int32)
            # Assign primes in decreasing order so the last write wins,
            # leaving the smallest prime factor (0 for primes).
            p = np.zeros(end - start, dtype=np.int32)
            for prime in primes:
                prime = int(prime)
                p[(-start) % prime::prime] = prime
            prime_mask = p == 0
            p[prime_mask] = n[prime_mask]
            m = n // p
            e = np.ones(len(n), dtype=np.int32)
            idx = np.flatnonzero(m % p == 0)
            while len(idx):
                e[idx] += 1
                m[idx] //= p[idx]
                idx = idx[m[idx] % p[idx] == 0]
            d[start:end] = d[m] * (e + 1)
        lo = hi
    return d


def _codes(n_max):
    d = _divisor_counts(n_max + 1)
    dt = np.empty(n_max, dtype=np.int32)
    odd = np.arange(1, n_max + 1, 2, dtype=np.int64)
    dt[0::2] = d[odd] * d[(odd + 1) // 2]
    even = np.arange(2, n_max + 1, 2, dtype=np.int64)
    dt[1::2] = d[even // 2] * d[even + 1]
    del d, odd, even
    present = np.bincount(dt) > 0
    mapping = np.cumsum(present, dtype=np.int32) - 1
    code = mapping[dt]
    return code, int(present.sum())


def _triples(code, values):
    n_max = len(code)
    block = 1_000_000
    sub = 32
    n_blocks = (n_max + block - 1) // block
    freq_block = np.zeros((n_blocks, values), dtype=np.int64)
    for i in range(n_blocks):
        freq_block[i] = np.bincount(
            code[i * block:(i + 1) * block], minlength=values)
    freq_before = np.zeros_like(freq_block)
    if n_blocks > 1:
        freq_before[1:] = np.cumsum(freq_block[:-1], axis=0)
    left_before = (np.sum(freq_before, axis=1, keepdims=True)
                   - np.cumsum(freq_before, axis=1))
    freq_after = np.zeros_like(freq_block)
    if n_blocks > 1:
        freq_after[:-1] = np.cumsum(freq_block[:0:-1], axis=0)[::-1]
    right_after = np.cumsum(freq_after, axis=1) - freq_after
    mask = np.triu(np.ones((sub, sub), bool), k=1)
    total = 0
    for bi in range(n_blocks):
        cb = code[bi * block:(bi + 1) * block]
        n = len(cb)
        left = left_before[bi][cb].astype(np.int64)
        right = right_after[bi][cb].astype(np.int64)
        n_sub = (n + sub - 1) // sub
        sub_id = np.arange(n) // sub
        freq_sub = np.bincount(
            sub_id * values + cb, minlength=n_sub * values
        ).reshape(n_sub, values)
        cum_before = np.cumsum(freq_sub, axis=0) - freq_sub
        left_sub = (np.sum(cum_before, axis=1, keepdims=True)
                    - np.cumsum(cum_before, axis=1))
        cum_after = np.zeros_like(freq_sub)
        if n_sub > 1:
            cum_after[:-1] = np.cumsum(freq_sub[:0:-1], axis=0)[::-1]
        right_sub = np.cumsum(cum_after, axis=1) - cum_after
        left += left_sub[sub_id, cb]
        right += right_sub[sub_id, cb]
        # Inside a sub-block: compare every pair of positions.  Padding
        # with the largest code keeps padded slots from being counted.
        x = np.full((n_sub, sub), values, dtype=np.int32)
        x.flat[:n] = cb
        left_in = np.empty((n_sub, sub), dtype=np.int64)
        right_in = np.empty((n_sub, sub), dtype=np.int64)
        for start in range(0, n_sub, 2000):
            chunk = x[start:start + 2000]
            greater = (chunk[:, :, None] > chunk[:, None, :]) & mask
            left_in[start:start + 2000] = np.count_nonzero(greater, axis=1)
            right_in[start:start + 2000] = np.count_nonzero(greater, axis=2)
        left += left_in.flat[:n]
        right += right_in.flat[:n]
        l0, l1 = left & 32767, left >> 15
        r0, r1 = right & 32767, right >> 15
        total += (int(np.dot(l0, r0))
                  + (int(np.dot(l0, r1)) + int(np.dot(l1, r0))) * (1 << 15)
                  + int(np.dot(l1, r1)) * (1 << 30))
    return total


def solve():
    code, values = _codes(60_000_000)
    return f"{_triples(code, values) % 10 ** 18:018d}"


if __name__ == "__main__":
    print(solve())
