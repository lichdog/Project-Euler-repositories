"""Problem 306: Count strip lengths up to 10^6 for which the first player wins the paper-strip game. https://projecteuler.net/problem=306
Approach: Painting two adjacent squares splits the strip, so Grundy numbers follow the Dawson's Kayles recurrence; they are computed directly up to 2000, where the known eventual period 34 (from n = 53) is verified over a long window and then used to count up to 10^6.
Answer: 852938
"""
import numpy as np

def solve(limit=10 ** 6):
    size = 2000
    grundy = np.zeros(size + 1, dtype=np.int64)
    for n in range(2, size + 1):
        present = np.zeros(64, dtype=bool)
        present[grundy[:n - 1] ^ grundy[n - 2::-1]] = True
        grundy[n] = int(np.argmin(present))
    start, period = 53, 34
    assert np.all(grundy[start:size - period] == grundy[start + period:size])
    if limit < start:
        return int(np.count_nonzero(grundy[1:limit + 1]))
    total = int(np.count_nonzero(grundy[1:start]))
    cycle = grundy[start:start + period]
    full, rem = divmod(limit - start + 1, period)
    total += full * int(np.count_nonzero(cycle))
    total += int(np.count_nonzero(cycle[:rem]))
    return total

if __name__ == "__main__":
    print(solve())
