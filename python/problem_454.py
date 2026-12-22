"""Problem 454: Count of solutions to 1/x+1/y=1/n with x<y<=10^12, summed over n.
https://projecteuler.net/problem=454
Approach: Parametrising by coprime ratios reduces the count to a sum over squarefree d of H(floor(L/d)), where H(M) counts pairs v<u<2v with uv<=M.  Small d are handled by a direct floor sum for H, medium d by a precomputed table of H up to 10^8 (from enumerating the pair products uv), and large d by grouping according to the small value floor(L/d) and counting squarefree integers in intervals via the mobius function.
Answer: {ans}
"""
import math
import numpy as np

def _h_direct(m):
    """H(m) = #{v<u<2v : uv<=m} by summing over v."""
    if m < 2:
        return 0
    v_max = int(math.isqrt(m)) + 1
    v = np.arange(1, v_max + 1, dtype=np.int64)
    counts = np.minimum(v - 1, m // v - v)
    return int(counts[counts > 0].sum())

def _h_table(limit):
    """Array H[0..limit] from the multiset of products uv, v<u<2v."""
    chunks = []
    v = 1
    while v * (v + 1) <= limit:
        u_max = min(2 * v - 1, limit // v)
        if u_max > v:
            chunks.append(v * np.arange(v + 1, u_max + 1, dtype=np.int64))
        v += 1
    products = np.concatenate(chunks) if chunks else np.empty(0, dtype=np.int64)
    counts = np.bincount(products, minlength=limit + 1)
    return np.cumsum(counts)

def _squarefree_flags(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0] = 0
    for p in range(2, int(limit ** 0.5) + 1):
        # Only prime p are needed; composite p*p marking is harmless but
        # wasteful, so test primality by a simple sieve array.
        pass
    # Sieve primes up to sqrt(limit), then mark multiples of p^2.
    root = int(limit ** 0.5)
    is_prime = bytearray(b"\x01") * (root + 1)
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(root ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i:root + 1:i] = b"\x00" * ((root - i * i) // i + 1)
    for p in range(2, root + 1):
        if is_prime[p]:
            step = p * p
            flags[step:limit + 1:step] = b"\x00" * ((limit - step) // step + 1)
    return flags

def _mobius(limit):
    mu = np.ones(limit + 1, dtype=np.int64)
    is_prime = bytearray(b"\x01") * (limit + 1)
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i:limit + 1:i] = b"\x00" * ((limit - i * i) // i + 1)
    for p in range(2, limit + 1):
        if is_prime[p]:
            mu[p::p] *= -1
            if p * p <= limit:
                mu[p * p::p * p] = 0
    mu[0] = 0
    return mu

def _squarefree_counts(xs, mu, mertens):
    """Q(x) = #{squarefree <= x} for each x in xs (numpy array)."""
    xs = np.asarray(xs, dtype=np.int64)
    result = np.zeros(len(xs), dtype=np.int64)
    split = 10000
    # Direct sum over i <= split with mu(i) != 0.
    idx = np.flatnonzero(mu[1:split + 1]) + 1
    for start in range(0, len(idx), 1000):
        block = idx[start:start + 1000]
        result += (mu[block][:, None] * (xs[None, :] // (block[:, None] ** 2))).sum(axis=0)
    # Tail i > split: group by q = floor(x / i^2).
    q_max = int(xs.max() // (split + 1) ** 2) if len(xs) else 0
    for q in range(1, q_max + 1):
        hi = np.sqrt(xs // q).astype(np.int64)
        lo = np.sqrt(xs // (q + 1)).astype(np.int64)
        # Correct float sqrt rounding.
        for arr, bound in ((hi, xs // q), (lo, xs // (q + 1))):
            while True:
                too_small = (arr + 1) * (arr + 1) <= bound
                if not too_small.any():
                    break
                arr[too_small] += 1
            while True:
                too_big = arr * arr > bound
                if not too_big.any():
                    break
                arr[too_big] -= 1
        hi_capped = np.minimum(hi, len(mu) - 1)
        lo_capped = np.maximum(lo, split)
        valid = hi_capped > lo_capped
        contrib = np.zeros(len(xs), dtype=np.int64)
        contrib[valid] = q * (mertens[hi_capped[valid]] - mertens[lo_capped[valid]])
        result += contrib
    return result

def _solve_large(limit, d1=10000, d2=10 ** 8):
    total = 0
    flags = _squarefree_flags(d2)
    # Small squarefree d: direct H.
    for d in range(1, d1):
        if flags[d]:
            total += _h_direct(limit // d)
    # Medium d: H table up to limit//d1.
    h = _h_table(limit // d1)
    chunk = 10 ** 7
    for start in range(d1, d2 + 1, chunk):
        end = min(start + chunk, d2 + 1)
        block = np.frombuffer(flags[start:end], dtype=np.uint8)
        d_values = np.flatnonzero(block).astype(np.int64) + start
        total += int(h[limit // d_values].sum())
    # Large d: group by m = limit//d < limit//d2.
    m_max = limit // d2
    if m_max >= 1:
        mu = _mobius(int(math.isqrt(limit)) + 1)
        mertens = np.cumsum(mu)
        ms = np.arange(1, m_max, dtype=np.int64)
        # Interval for given m: d in (max(d2, limit//(m+1)), limit//m].
        upper = limit // ms
        lower = np.maximum(d2, limit // (ms + 1))
        xs = np.concatenate([upper, lower])
        q_values = _squarefree_counts(xs, mu, mertens)
        counts = q_values[:len(ms)] - q_values[len(ms):]
        total += int((h[ms] * counts).sum())
    return total

def solve(limit=10 ** 12):
    if limit < 10 ** 6:
        # Direct coprime-pair form, used only for tiny inputs.
        total = 0
        v = 1
        while v * (v + 1) <= limit:
            for u in range(v + 1, 2 * v):
                if math.gcd(u, v) == 1:
                    total += limit // (u * v)
            v += 1
        return total
    return _solve_large(limit)

if __name__ == "__main__":
    print(solve())
