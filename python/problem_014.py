"""Find the starting value below one million with the longest Collatz chain.

Approach: Memoise chain lengths in a cache array and reuse them for every later start.
Answer: 837799
"""
def solve():
    limit = 1_000_000
    cache = [0] * limit
    cache[1] = 1
    best_start, best_len = 1, 1
    for start in range(2, limit):
        n, steps = start, 0
        while n >= limit or cache[n] == 0:
            n = n // 2 if n % 2 == 0 else 3 * n + 1
            steps += 1
        length = steps + cache[n]
        cache[start] = length
        if length > best_len:
            best_start, best_len = start, length
    return best_start


if __name__ == "__main__":
    print(solve())
