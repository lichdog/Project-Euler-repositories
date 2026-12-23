"""Problem 502: Counting castles F(10^12,100) + F(10000,10000) + F(100,10^12) modulo 1000000007.
https://projecteuler.net/problem=502
Approach: A castle is a column-height profile H_1..H_w with values in [1,h] and maximum h; its block count is H_1 plus the sum of positive height increments.  Counting profiles by last height and block-count parity gives a transition computable with prefix sums.  The three terms use, respectively, transfer-matrix exponentiation, the O(w h) transition DP, and interpolation in h (for fixed w the count at even h is a polynomial in h/2 of degree w-1).
"""
import numpy as np

MOD = 1_000_000_007


def _count_max_at_most(width, height):
    """Profiles of given width, heights in [1,height], even block count."""
    if height <= 0:
        return 0
    dp = np.zeros((height, 2), dtype=np.int64)
    dp[np.arange(height), (np.arange(height) + 1) % 2] = 1
    signs = np.where(np.arange(height) % 2 == 0, 1, -1).astype(np.int64)
    prefix = np.empty_like(dp)
    alternating = np.empty_like(dp)
    for _ in range(1, width):
        prefix[0] = 0
        alternating[0] = 0
        if height > 1:
            np.cumsum(dp[:-1], axis=0, out=prefix[1:])
            np.cumsum(dp[:-1] * signs[:-1, None], axis=0, out=alternating[1:])
        same_parity = (prefix + signs[:, None] * alternating) // 2
        different_parity = prefix - same_parity
        suffix = dp.sum(axis=0) - prefix
        new = np.empty_like(dp)
        new[:, 0] = suffix[:, 0] + same_parity[:, 0] + different_parity[:, 1]
        new[:, 1] = suffix[:, 1] + same_parity[:, 1] + different_parity[:, 0]
        dp = new % MOD
    return int(dp[:, 0].sum() % MOD)


def F(width, height):
    return (_count_max_at_most(width, height)
            - _count_max_at_most(width, height - 1)) % MOD


def _matrix_multiply(left, right):
    left_low, left_high = left & 32767, left >> 15
    right_low, right_high = right & 32767, right >> 15
    return (left_low @ right_low
            + 32768 * (left_low @ right_high + left_high @ right_low)
            + 32768 ** 2 * (left_high @ right_high)) % MOD


def _count_huge_width(width, height):
    size = 2 * height
    transition = np.zeros((size, size), dtype=np.int64)
    for old_height in range(height):
        for parity in range(2):
            for new_height in range(height):
                flip = (new_height - old_height) % 2 if new_height > old_height else 0
                transition[new_height * 2 + (parity ^ flip),
                           old_height * 2 + parity] = 1
    vector = np.zeros(size, dtype=np.int64)
    for height_index in range(height):
        vector[height_index * 2 + (height_index + 1) % 2] = 1
    exponent = width - 1
    while exponent:
        if exponent & 1:
            low, high = transition & 32767, transition >> 15
            vec_low, vec_high = vector & 32767, vector >> 15
            vector = (low @ vec_low
                      + 32768 * (low @ vec_high + high @ vec_low)
                      + 32768 ** 2 * (high @ vec_high)) % MOD
        exponent >>= 1
        if exponent:
            transition = _matrix_multiply(transition, transition)
    return int(vector[0::2].sum() % MOD)


def _lagrange(xs, ys, x):
    total = 0
    for i in range(len(xs)):
        numerator = 1
        denominator = 1
        for j in range(len(xs)):
            if i == j:
                continue
            numerator = numerator * (x - xs[j]) % MOD
            denominator = denominator * (xs[i] - xs[j]) % MOD
        total = (total + ys[i] * numerator * pow(denominator, -1, MOD)) % MOD
    return total


def solve():
    huge_width = (_count_huge_width(10 ** 12, 100)
                  - _count_huge_width(10 ** 12, 99)) % MOD
    square = F(10000, 10000)
    # F(100, 2m) is a polynomial in m of degree 99.
    points = list(range(1, 101))
    values = [F(100, 2 * m) for m in points]
    huge_height = _lagrange(points, values, 5 * 10 ** 11)
    return (huge_width + square + huge_height) % MOD


if __name__ == "__main__":
    print(solve())
