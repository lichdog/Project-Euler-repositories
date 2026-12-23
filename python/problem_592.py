"""Problem 592: Last twelve hex digits before the trailing zeroes of (20!)!.
https://projecteuler.net/problem=592
Approach: Work modulo 2^48 with the odd part of the factorial, using
O(N) = P(N) * O(N//2) where P(N) is the product of odd numbers up to N. The
product over a full period 2^48 is 1, and blocks of size 2^24 are handled by
expanding (base + r) to first order in base, with prefix products of odd
residues and prefix sums of their inverses precomputed by NumPy.
"""
import math

import numpy as np

BLOCK = 1 << 24
MASK48 = (1 << 48) - 1
MASK24 = (1 << 24) - 1


class OddProducts:
    def __init__(self):
        odds = np.arange(1, BLOCK, 2, dtype=np.uint64)
        self.prod_prefix = np.cumprod(odds) & np.uint64(MASK48)
        inv = np.ones_like(odds)
        for _ in range(5):  # Newton iteration for inverses modulo 2^24
            inv = (inv * (2 - odds * inv)) & np.uint64(MASK24)
        self.inv_sum_prefix = np.cumsum(inv) & np.uint64(MASK24)
        self.block_product = int(self.prod_prefix[-1])
        self.block_inv_sum = int(self.inv_sum_prefix[-1])

    def product_odd_upto(self, x):
        x %= 1 << 48
        blocks, rem = divmod(x, BLOCK)
        result = 1
        if blocks:
            result = pow(self.block_product, blocks, 1 << 48)
            correction = (
                1 + BLOCK * self.block_inv_sum * (blocks * (blocks - 1) // 2)
            ) & MASK48
            result = result * correction & MASK48
        if rem >= 1:
            idx = (rem + 1) // 2
            base = blocks * BLOCK
            partial = int(self.prod_prefix[idx - 1])
            partial = (
                partial
                * ((1 + base * int(self.inv_sum_prefix[idx - 1])) & MASK48)
                & MASK48
            )
            result = result * partial & MASK48
        return result

    def odd_factorial(self, n):
        result = 1
        while n:
            result = result * self.product_odd_upto(n) & MASK48
            n //= 2
        return result


def solve():
    n = math.factorial(20)
    v2 = n - bin(n).count("1")  # exponent of 2 in n!
    value = OddProducts().odd_factorial(n) * pow(2, v2 % 4) & MASK48
    return format(value, "012X")


if __name__ == "__main__":
    print(solve())
