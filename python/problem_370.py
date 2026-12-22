"""Problem 370: Count geometric integer triangles by perimeter.
https://projecteuler.net/problem=370
Approach: Primitive triangles are (x^2, xy, y^2) with x <= y < phi*x and
coprime x, y.  Summing floor(P/(x^2+xy+y^2)) over coprime pairs is
transformed, via Mobius inversion, into a sum over squarefree s of lattice
counts N(P/s), split at s = 20833; the tail is enumerated pair by pair
using squarefree counting values.
"""
import math

import numpy as np

PHI = (1 + math.sqrt(5)) / 2


def _summatory_floor_phi(n):
    """sum_{x=1}^n floor(phi*x) for an array n, by reciprocity."""
    n = np.array(n, dtype=np.int64)
    total = np.zeros_like(n)
    u, v, sign = 1, 2, 1
    sqrt5 = np.sqrt(np.longdouble(5))
    while np.any(n > 0):
        a0 = (u + 2) // v
        total += sign * a0 * (n * (n + 1) // 2)
        u -= a0 * v
        delta = (u + sqrt5) / v
        new_n = np.floor(n.astype(np.longdouble) * delta).astype(np.int64)
        total += sign * n * new_n
        sign = -sign
        v = (5 - u * u) // v
        u = -u
        n = new_n
    return total


def _lattice_counts(perimeter, s_values):
    """N(perimeter//s) for each s: pairs x<=y<phi*x, x^2+xy+y^2<=Y."""
    y_limits = perimeter // s_values
    x_a = np.maximum(
        0, np.sqrt(y_limits / (3 + math.sqrt(5))).astype(np.int64) - 2)
    totals = (_summatory_floor_phi(x_a) - x_a * (x_a + 1) // 2 + x_a)
    for i, y_limit in enumerate(y_limits):
        y_limit = int(y_limit)
        if y_limit < 3:
            continue
        x_b = math.isqrt(y_limit // 3)
        x = np.arange(int(x_a[i]) + 1, x_b + 1, dtype=np.int64)
        if len(x) == 0:
            continue
        y_ell = np.floor(
            (-x + np.sqrt(4 * y_limit - 3 * x.astype(np.float64) ** 2))
            / 2).astype(np.int64)
        q = x * x + x * y_ell + y_ell * y_ell
        y_ell = np.where(q > y_limit, y_ell - 1, y_ell)
        y1 = y_ell + 1
        q1 = x * x + x * y1 + y1 * y1
        y_ell = np.where(q1 <= y_limit, y1, y_ell)
        y = np.minimum(y_ell, np.floor(PHI * x).astype(np.int64))
        totals[i] += np.sum(np.maximum(0, y - x + 1))
    return totals


def _squarefree_upto(n):
    squarefree = np.ones(n + 1, dtype=bool)
    if n >= 0:
        squarefree[0] = False
    for p in range(2, math.isqrt(n) + 1):
        squarefree[p * p::p * p] = False
    return squarefree


def _mobius_upto(n):
    mu = np.ones(n + 1, dtype=np.int8)
    remainder = np.arange(n + 1, dtype=np.int64)
    limit = math.isqrt(n)
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    for p in np.flatnonzero(sieve):
        p = int(p)
        mu[p::p] *= -1
        if p * p <= n:
            mu[p * p::p * p] = 0
        remainder[p::p] //= p
        power = p * p
        while power <= n:
            remainder[power::power] //= p
            if power > n // p:
                break
            power *= p
    mu[remainder > 1] *= -1
    mu[0] = 0
    if n >= 1:
        mu[1] = 1
    return mu


def _squarefree_counts_large(values):
    """Count of squarefree integers <= each value, for large values."""
    values = np.array(values, dtype=np.int64)
    if len(values) == 0:
        return np.zeros(0, dtype=np.int64)
    max_e = math.isqrt(int(values.max()))
    mu = _mobius_upto(max_e)
    mertens = np.cumsum(mu, dtype=np.int64)
    e0 = min(20000, max_e)
    result = np.zeros(len(values), dtype=np.int64)
    es = np.flatnonzero(mu[:e0 + 1]).astype(np.int64)
    e_squares = es * es
    mu_es = mu[es].astype(np.int64)
    for start in range(0, len(values), 128):
        chunk = values[start:start + 128]
        result[start:start + 128] += np.sum(
            mu_es * (chunk[:, None] // e_squares[None, :]), axis=1)
        k_max = int(chunk.max() // (e0 * e0))
        if k_max < 1:
            continue
        ks = np.arange(1, k_max + 1, dtype=np.int64)
        quotients = chunk[:, None] // ks[None, :]
        e_max = np.sqrt(quotients.astype(np.float64)).astype(np.int64)
        for _ in range(2):
            e_max = np.where((e_max + 1) ** 2 <= quotients,
                             e_max + 1, e_max)
            e_max = np.where(e_max ** 2 > quotients, e_max - 1, e_max)
        quotients_next = chunk[:, None] // (ks[None, :] + 1)
        e_min = np.sqrt(quotients_next.astype(np.float64)).astype(np.int64) + 1
        for _ in range(2):
            e_min = np.where(e_min ** 2 <= quotients_next,
                             e_min + 1, e_min)
            e_min = np.where((e_min - 1) ** 2 > quotients_next,
                             e_min - 1, e_min)
        e_min = np.maximum(e_min, e0 + 1)
        valid = e_max >= e_min
        terms = np.where(
            valid,
            ks[None, :] * (mertens[np.clip(e_max, 0, max_e)]
                           - mertens[np.clip(e_min - 1, 0, max_e)]),
            0)
        result[start:start + 128] += np.sum(terms, axis=1)
    return result


def solve(perimeter=25_000_000_000_000, split=20833):
    squarefree = _squarefree_upto(split)
    s_values = np.flatnonzero(squarefree).astype(np.int64)
    total = int(np.sum(_lattice_counts(perimeter, s_values)))

    q_limit = (perimeter - 1) // split
    x_max = math.isqrt(q_limit // 3)
    small_limit = min(50_000_000, perimeter // 3)
    qfree_prefix = np.cumsum(_squarefree_upto(small_limit), dtype=np.int32)
    qfree_split = int(qfree_prefix[split])
    large_values = []
    tail = 0
    block = 256
    for x0 in range(1, x_max + 1, block):
        xs = np.arange(x0, min(x_max, x0 + block - 1) + 1, dtype=np.int64)
        y_ell = np.floor(
            (-xs + np.sqrt(4 * q_limit - 3 * xs.astype(np.float64) ** 2))
            / 2).astype(np.int64)
        q = xs * xs + xs * y_ell + y_ell * y_ell
        y_ell = np.where(q > q_limit, y_ell - 1, y_ell)
        y1 = y_ell + 1
        q1 = xs * xs + xs * y1 + y1 * y1
        y_ell = np.where(q1 <= q_limit, y1, y_ell)
        y_max = np.minimum(np.floor(PHI * xs).astype(np.int64), y_ell)
        ys = np.arange(1, int(y_max.max()) + 1, dtype=np.int64)
        x_grid = xs[:, None]
        y_grid = ys[None, :]
        mask = (y_grid >= x_grid) & (y_grid <= y_max[:, None])
        x_vals = np.broadcast_to(x_grid, mask.shape)[mask]
        y_vals = np.broadcast_to(y_grid, mask.shape)[mask]
        q_vals = x_vals * x_vals + x_vals * y_vals + y_vals * y_vals
        ratios = perimeter // q_vals
        ratios = ratios[ratios > split]
        small = ratios[ratios <= small_limit]
        if len(small):
            tail += int(np.sum(qfree_prefix[small].astype(np.int64)
                               - qfree_split))
        large = ratios[ratios > small_limit]
        if len(large):
            large_values.extend(large.tolist())
    if large_values:
        tail += int(np.sum(_squarefree_counts_large(large_values)
                           - qfree_split))
    return total + tail


if __name__ == "__main__":
    print(solve())
