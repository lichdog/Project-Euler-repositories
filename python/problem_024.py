"""Find the millionth ordering of the digits 0-9 in lexicographic order.

Approach: Use the factorial number system: each block of permutations fixes one digit at a time.
Answer: 2783915460
"""
from math import factorial

def solve():
    digits = list("0123456789")
    rank = 1_000_000 - 1  # zero-based
    result = []
    for size in range(9, -1, -1):
        index, rank = divmod(rank, factorial(size))
        result.append(digits.pop(index))
    return int("".join(result))


if __name__ == "__main__":
    print(solve())
