"""Problem 160: Find the last five digits before the trailing zeros of (10^12)!.
Approach: Remove factors 2 and 5 recursively using periodicity modulo 100000, then multiply back the excess power of two.
Answer: 16576
"""
from functools import lru_cache
def solve():
    modulus = 100000
    prefix = [1] * (modulus + 1)
    for i in range(1, modulus + 1):
        prefix[i] = prefix[i - 1] * (i if i % 2 and i % 5 else 1) % modulus
    @lru_cache(maxsize=None)
    def odd_part_product(n):
        if n == 0:
            return 1
        return prefix[n % modulus] * odd_part_product(n // 2) % modulus
    @lru_cache(maxsize=None)
    def stripped_factorial(n):
        if n == 0:
            return 1
        return odd_part_product(n) * stripped_factorial(n // 5) % modulus
    def exponent_in_factorial(n, p):
        total = 0
        while n:
            n //= p
            total += n
        return total
    n = 10 ** 12
    excess_twos = exponent_in_factorial(n, 2) - exponent_in_factorial(n, 5)
    return stripped_factorial(n) * pow(2, excess_twos, modulus) % modulus
if __name__ == "__main__":
    print(solve())
