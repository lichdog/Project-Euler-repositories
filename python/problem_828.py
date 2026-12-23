"""Numbers challenge: cheapest subset reaching each target.

https://projecteuler.net/problem=828

For each of the 200 problems, subset DP over the six given numbers computes
the set of values achievable from each subset using +, -, *, / with all
intermediates positive integers (subtraction only when positive, division
only when exact).  The score s_n is the smallest sum of a subset whose
achievable set contains the target.  The answer is
sum_n 3^n s_n mod 1005075251.

The 200 challenges are read from data/problem_828_numbers.txt next to
this file; problems with no solution score 0.

Answer: 148693670
"""
import os

MOD = 1005075251


def achievable(numbers):
    """Achievable value sets for every subset mask of numbers."""
    n = len(numbers)
    sets = [set() for _ in range(1 << n)]
    for i, x in enumerate(numbers):
        sets[1 << i] = {x}
    for mask in range(1 << n):
        if mask & (mask - 1) == 0:
            continue
        low = mask & -mask
        sub = (mask - 1) & mask
        while sub:
            if sub & low:
                other = mask ^ sub
                if other:
                    out = sets[mask]
                    for x in sets[sub]:
                        for y in sets[other]:
                            out.add(x + y)
                            out.add(x * y)
                            if x > y:
                                out.add(x - y)
                            elif y > x:
                                out.add(y - x)
                            if y and x % y == 0:
                                out.add(x // y)
                            if x and y % x == 0:
                                out.add(y // x)
            sub = (sub - 1) & mask
    return sets


def min_score(target, numbers):
    sets = achievable(numbers)
    best = None
    for mask, values in enumerate(sets):
        if target in values:
            score = sum(numbers[i] for i in range(len(numbers))
                        if mask >> i & 1)
            if best is None or score < best:
                best = score
    return best


def solve():
    assert min_score(211, [2, 3, 4, 6, 7, 25]) == 40
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "data", "problem_828_numbers.txt")
    if not os.path.exists(path):
        raise FileNotFoundError(
            "828 data file missing: expected " + path)
    total = 0
    with open(path) as f:
        lines = [line.strip() for line in f if line.strip()]
    assert len(lines) == 200
    for n, line in enumerate(lines, 1):
        target_s, numbers_s = line.split(":")
        target = int(target_s)
        numbers = [int(x) for x in numbers_s.split(",")]
        s_n = min_score(target, numbers) or 0
        total = (total + pow(3, n, MOD) * s_n) % MOD
    print(total)
    return total


if __name__ == "__main__":
    solve()
