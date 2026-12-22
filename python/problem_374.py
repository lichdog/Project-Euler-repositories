"""Problem 374: Sum over n of maximal distinct-partition product times part count.
https://projecteuler.net/problem=374
Approach: Between consecutive triangular-like thresholds the optimal parts
are a near-consecutive block, giving a closed form per interval involving
factorials and harmonic numbers.  Blocks are evaluated modulo the given
prime with vectorised prefix products and batch inversion.
"""
import math

import numpy as np

MOD = 982451653


def _prefix_product_mod(values):
    result = values.astype(np.int64).copy()
    offset = 1
    while offset < len(result):
        result[offset:] = result[offset:] * result[:-offset] % MOD
        offset <<= 1
    return result


def _batch_inverses(values):
    prefix = _prefix_product_mod(values)
    suffix = _prefix_product_mod(values[::-1])[::-1]
    inv_total = pow(int(prefix[-1]), MOD - 2, MOD)
    before = np.empty_like(prefix)
    before[0] = 1
    before[1:] = prefix[:-1]
    after = np.empty_like(suffix)
    after[-1] = 1
    after[:-1] = suffix[1:]
    return inv_total * before % MOD * after % MOD


def solve(limit=10 ** 14):
    if limit < 2:
        return limit
    # Largest t with S_t = t(t+1)/2 - 1 <= limit.
    t_max = int((math.isqrt(8 * limit + 9) - 1) // 2)
    while t_max * (t_max + 1) // 2 - 1 > limit:
        t_max -= 1
    while (t_max + 1) * (t_max + 2) // 2 - 1 <= limit:
        t_max += 1

    total = 1  # n = 1 term
    inv2 = (MOD + 1) // 2
    # Full intervals t = 2 .. t_max-1, in blocks.
    carry_fact = 2  # t0! for t0 = 2
    carry_h = (1 + inv2) % MOD  # H_{t0} for t0 = 2
    block_size = 1 << 20
    t0 = 2
    while t0 < t_max:
        t1 = min(t_max, t0 + block_size)
        numbers = np.arange(t0 + 1, t1 + 1, dtype=np.int64)  # d = t+1 values
        prefix = _prefix_product_mod(numbers)
        fact = carry_fact * prefix % MOD  # (t+1)! for t in block
        inverses = _batch_inverses(numbers)
        harmonic = (carry_h + np.cumsum(inverses, dtype=np.int64)) % MOD
        t_vals = np.arange(t0, t1, dtype=np.int64)
        bracket = (harmonic - 1 + (t_vals + 2) % MOD * inverses % MOD * inv2) % MOD
        terms = (t_vals - 1) % MOD * fact % MOD * bracket % MOD
        total = (total + int(terms.sum(dtype=np.int64))) % MOD
        carry_fact = int(fact[-1])  # t1!
        carry_h = int(harmonic[-1])  # H_{t1}
        t0 = t1

    # Partial interval t = t_max.
    t = t_max
    r_max = limit - (t * (t + 1) // 2 - 1)
    fact = carry_fact * (t + 1) % MOD  # (t+1)!
    m = t - 1
    partial = 0
    r1 = min(r_max, t - 2)
    if r1 >= 0:
        # Sum_{r=0}^{r1} fact / (t+1-r), via batch inverses.
        denominators = np.arange(t + 1 - r1, t + 2, dtype=np.int64)
        partial += fact * int(_batch_inverses(denominators).sum(dtype=np.int64)) % MOD
    if r_max >= t - 1:
        partial += fact * inv2 % MOD
    if r_max >= t:
        partial += fact * (t + 2) % MOD * inv2 % MOD * pow(t + 1, MOD - 2, MOD) % MOD
    total = (total + m * (partial % MOD)) % MOD
    return total


if __name__ == "__main__":
    print(solve())
