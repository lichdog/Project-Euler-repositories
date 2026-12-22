"""Problem 145: Count reversible numbers below one billion.
Approach: For each length, enumerate the digit-pair sums and simulate the addition carries from both ends, weighting by how many digit pairs give each sum.
Answer: 608720
"""
from itertools import product
def pair_counts(outer):
    counts = [0] * 19
    low = 1 if outer else 0
    for first in range(low, 10):
        for last in range(low, 10):
            counts[first + last] += 1
    return counts
def count_length(length):
    pairs = length // 2
    weights = [pair_counts(True)] + [pair_counts(False)] * (pairs - 1) if pairs else []
    total = 0
    for sums in product(range(19), repeat=pairs):
        weight = 1
        for index, digit_sum in enumerate(sums):
            weight *= weights[index][digit_sum]
            if weight == 0:
                break
        if weight == 0:
            continue
        carry = 0
        valid = True
        for digit_sum in sums:
            if (digit_sum + carry) % 2 == 0:
                valid = False
                break
            carry = 1 if digit_sum + carry >= 10 else 0
        if not valid:
            continue
        middle_digits = range(10) if length % 2 else [None]
        for middle in middle_digits:
            middle_carry = carry
            if middle is not None:
                if (2 * middle + middle_carry) % 2 == 0:
                    continue
                middle_carry = 1 if 2 * middle + middle_carry >= 10 else 0
            high_carry = middle_carry
            for digit_sum in reversed(sums):
                if (digit_sum + high_carry) % 2 == 0:
                    break
                high_carry = 1 if digit_sum + high_carry >= 10 else 0
            else:
                total += weight
    return total
def solve():
    return sum(count_length(length) for length in range(1, 10))
if __name__ == "__main__":
    print(solve())
