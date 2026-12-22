"""Problem 179: Count n below 10^7 for which n and n+1 have the same number of positive divisors.
Approach: With numpy, count for every n its divisors up to sqrt(n) by adding 1 to multiples of i starting at i^2; double the count and correct perfect squares, then compare neighbours.
Answer: 986262
"""
import numpy as np

def solve():
    n_max = 10 ** 7
    cnt = np.zeros(n_max + 1, dtype=np.int16)
    for i in range(1, int(n_max ** 0.5) + 1):
        cnt[i * i::i] += 1
    d = 2 * cnt.astype(np.int32)
    roots = np.arange(int(n_max ** 0.5) + 1)
    d[roots * roots] -= 1
    return int((d[1:n_max] == d[2:n_max + 1]).sum())
if __name__ == "__main__":
    print(solve())
