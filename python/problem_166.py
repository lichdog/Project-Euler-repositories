"""Problem 166: Count 4 by 4 digit grids whose rows, columns and both diagonals all have the same sum.
Approach: Meet in the middle on the top two rows, aggregating by row sum, column sums and diagonal partial sums, then match complementary signatures for the bottom half.
Answer: 7130034
"""
from collections import defaultdict
def solve():
    rows_by_sum = defaultdict(list)
    for a in range(10):
        for b in range(10):
            for c in range(10):
                for d in range(10):
                    s = a + b + c + d
                    first = (s << 25) | (a << 20) | (b << 15) | (c << 10) | (a << 5) | d
                    second = (a << 20) | (b << 15) | (c << 10) | (b << 5) | c
                    rows_by_sum[s].append((first, second))
    counts = {}
    get = counts.get
    for rows in rows_by_sum.values():
        seconds = [second for _, second in rows]
        for first, _ in rows:
            for second in seconds:
                key = first + second
                counts[key] = get(key, 0) + 1
    total = 0
    for key, count in counts.items():
        d2 = key & 31
        d1 = (key >> 5) & 31
        c3 = (key >> 10) & 31
        c2 = (key >> 15) & 31
        c1 = (key >> 20) & 31
        s = key >> 25
        complement = ((s << 25) | ((c1 + c2 + c3 - s) << 20) | ((s - c3) << 15)
                      | ((s - c2) << 10) | ((s - d1) << 5) | (s - d2))
        total += count * get(complement, 0)
    return total
if __name__ == "__main__":
    print(solve())
