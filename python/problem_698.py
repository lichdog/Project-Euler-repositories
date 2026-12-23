"""Problem 698: 123 Numbers.
https://projecteuler.net/problem=698
Approach: A 123-number uses only digits 1, 2, 3 and the count of each digit
present is itself a 123-number. For a given length L the admissible digit
counts are 0 and the 123-numbers up to L, so the count of length-L numbers
is a sum of multinomial coefficients over count triples. Cumulating over L
locates the length of the target rank, then digits are fixed one at a time,
counting completions over admissible count triples at each step.
"""

import math
from functools import lru_cache


@lru_cache(maxsize=None)
def is_123(m):
    if m in (1, 2, 3):
        return True
    s = str(m)
    if any(ch not in "123" for ch in s):
        return False
    return all(is_123(s.count(ch)) for ch in "123" if s.count(ch))


def allowed_counts(length):
    return [0] + [m for m in range(1, length + 1) if is_123(m)]


def count_length(length):
    allowed = allowed_counts(length)
    allowed_set = set(allowed)
    total = 0
    for a in allowed:
        for b in allowed:
            c = length - a - b
            if c in allowed_set:
                total += math.factorial(length) // (
                    math.factorial(a) * math.factorial(b) * math.factorial(c)
                )
    return total


def nth_123(n):
    length = 1
    cumulative = 0
    while True:
        count = count_length(length)
        if cumulative + count >= n:
            break
        cumulative += count
        length += 1
    rank = n - cumulative  # 1-indexed within this length
    allowed = allowed_counts(length)
    allowed_set = set(allowed)
    used = [0, 0, 0]
    digits = []
    for pos in range(length):
        remaining = length - pos - 1
        for d in range(3):
            used[d] += 1
            completions = 0
            for a in allowed:
                if a < used[0]:
                    continue
                for b in allowed:
                    if b < used[1]:
                        continue
                    c = length - a - b
                    if c in allowed_set and c >= used[2]:
                        completions += math.factorial(remaining) // (
                            math.factorial(a - used[0])
                            * math.factorial(b - used[1])
                            * math.factorial(c - used[2])
                        )
            if rank > completions:
                rank -= completions
                used[d] -= 1
            else:
                digits.append(str(d + 1))
                break
    return "".join(digits)


def solve():
    return int(nth_123(111111111111222333)) % 123123123


if __name__ == "__main__":
    print(solve())
