"""Problem 598: Pairs a<=b with a*b = 100! and equally many divisors.
https://projecteuler.net/problem=598
Approach: If 100! has prime exponents e_i and a has exponents x_i, equality
of divisor counts is prod(x_i+1) = prod(e_i-x_i+1). For the small exponents
(e_i <= 9) the ratio of the two sides is tracked by its exponents of
2, 3, 5, 7 in a DP; the four large exponents are enumerated in two halves
and matched by the remaining part of the ratio. Halving removes the a/b swap.
"""
import math
from collections import defaultdict


def primes_upto(n):
    sieve = [True] * (n + 1)
    result = []
    for i in range(2, n + 1):
        if sieve[i]:
            result.append(i)
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return result


def split_ratio(numerator, denominator):
    """Exponents of 2,3,5,7 in the ratio, plus the reduced remaining fraction."""
    exponents = []
    for p in (2, 3, 5, 7):
        e = 0
        while numerator % p == 0:
            numerator //= p
            e += 1
        while denominator % p == 0:
            denominator //= p
            e -= 1
        exponents.append(e)
    g = math.gcd(numerator, denominator)
    return tuple(exponents), numerator // g, denominator // g


def count_pairs(n):
    exponents = []
    for p in primes_upto(n):
        e = 0
        power = p
        while power <= n:
            e += n // power
            power *= p
        exponents.append(e)
    small = [e for e in exponents if e <= 9]
    large = [e for e in exponents if e > 9]

    dp = {(0, 0, 0, 0): 1}
    for e in small:
        options = [split_ratio(x + 1, e - x + 1)[0] for x in range(e + 1)]
        nd = defaultdict(int)
        for vector, count in dp.items():
            for option in options:
                nd[tuple(vector[i] + option[i] for i in range(4))] += count
        dp = nd

    def enumerate_group(group):
        entries = [((0, 0, 0, 0), 1, 1)]
        for e in group:
            new_entries = []
            for vector, num, den in entries:
                for x in range(e + 1):
                    option, a, b = split_ratio(x + 1, e - x + 1)
                    new_num, new_den = num * a, den * b
                    g = math.gcd(new_num, new_den)
                    new_entries.append(
                        (
                            tuple(vector[i] + option[i] for i in range(4)),
                            new_num // g,
                            new_den // g,
                        )
                    )
            entries = new_entries
        return entries

    half = len(large) // 2
    first = enumerate_group(large[:half])
    second = enumerate_group(large[half:])
    second_by_fraction = defaultdict(list)
    for vector, num, den in second:
        second_by_fraction[(num, den)].append(vector)

    total = 0
    for vector, num, den in first:
        for vector2 in second_by_fraction.get((den, num), []):
            needed = tuple(-(vector[i] + vector2[i]) for i in range(4))
            total += dp.get(needed, 0)
    assert total % 2 == 0
    return total // 2


def solve():
    return count_pairs(100)


if __name__ == "__main__":
    print(solve())
