"""Problem 93: Find four digits giving the longest run of consecutive integers from arithmetic expressions.
Approach: For each digit set, recursively combine subsets with the four operations using exact fractions.
Answer: 1258
"""
from fractions import Fraction
from itertools import combinations
def values(digits):
    memo = {}
    def rec(indices):
        if indices in memo:
            return memo[indices]
        if len(indices) == 1:
            result = {Fraction(digits[indices[0]])}
        else:
            result = set()
            idx = list(indices)
            for mask in range(1 << (len(idx) - 1)):
                left = tuple([idx[0]] + [idx[i + 1] for i in range(len(idx) - 1) if mask >> i & 1])
                right = tuple(idx[i + 1] for i in range(len(idx) - 1) if not (mask >> i & 1))
                if not right:
                    continue
                for a in rec(left):
                    for b in rec(right):
                        result.update((a + b, a - b, b - a, a * b))
                        if b:
                            result.add(a / b)
                        if a:
                            result.add(b / a)
        memo[indices] = result
        return result
    return rec(tuple(range(len(digits))))
def solve():
    best_run, best_digits = -1, None
    for digits in combinations(range(1, 10), 4):
        made = {int(v) for v in values(digits) if v.denominator == 1 and v > 0}
        run = 0
        while run + 1 in made:
            run += 1
        if run > best_run:
            best_run, best_digits = run, digits
    return "".join(map(str, best_digits))
if __name__ == "__main__":
    print(solve())
