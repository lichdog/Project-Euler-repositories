"""Count starting numbers below one million whose digit-factorial chain has
exactly 60 non-repeating terms.

Approach: memoised chain lengths over the map n -> sum of factorials of its
digits, resolving cycles explicitly when a walk re-enters its own path.
Answer: 402
"""
from math import factorial

FACT = [factorial(d) for d in range(10)]


def next_term(n):
    total = 0
    if n == 0:
        return FACT[0]
    while n:
        total += FACT[n % 10]
        n //= 10
    return total


def solve():
    cache = {}

    def chain_length(start):
        path = []
        position = {}
        n = start
        while n not in cache and n not in position:
            position[n] = len(path)
            path.append(n)
            n = next_term(n)
        if n in cache:
            length = cache[n]
            for node in reversed(path):
                length += 1
                cache[node] = length
        else:
            cycle_start = position[n]
            cycle_len = len(path) - cycle_start
            for i, node in enumerate(path):
                if i >= cycle_start:
                    cache[node] = cycle_len
                else:
                    cache[node] = cycle_len + (cycle_start - i)
        return cache[start]

    return sum(1 for n in range(1_000_000) if chain_length(n) == 60)


if __name__ == "__main__":
    print(solve())
