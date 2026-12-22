"""Problem 477: Optimal first-player score in a take-from-either-end game on a pseudorandom sequence of length 10^8.
https://projecteuler.net/problem=477
Approach: The sequence has a short tail and cycle; interval DP over all starts in the tail plus one cycle becomes periodic in the interval length with a constant increment per cycle, which extrapolates to 10^8.
"""
import numpy as np

MOD = 1_000_000_007


def sequence_tail_cycle():
    seen = {}
    seq = []
    x = 0
    while x not in seen:
        seen[x] = len(seq)
        seq.append(x)
        x = (x * x + 45) % MOD
    tail = seen[x]
    return np.array(seq, dtype=np.int64), tail


def solve(n=10**8):
    s, tail = sequence_tail_cycle()
    m = len(s)
    cycle = m - tail
    base = m + (n - m) % cycle
    D = s.copy()
    Dnew = np.empty_like(D)
    tmp = np.empty_like(D)
    right = s.copy()
    D_base = None
    for length in range(2, base + cycle + 1):
        append = right[tail]
        right[:-1] = right[1:]
        right[-1] = append
        np.subtract(s[:-1], D[1:], out=tmp[:-1])
        tmp[-1] = s[-1] - D[tail]
        np.subtract(right, D, out=Dnew)
        np.maximum(Dnew, tmp, out=Dnew)
        D, Dnew = Dnew, D
        if length == base:
            D_base = D.copy()
    delta = D - D_base
    if not np.all(delta == delta[0]):
        raise AssertionError("periodicity check failed")
    blocks = (n - base) // cycle
    diff = int(D_base[0]) + int(delta[0]) * blocks
    total = int(s[:tail].sum())
    remaining = n - tail
    total += int(s[tail:].sum()) * (remaining // cycle)
    total += int(s[tail : tail + remaining % cycle].sum())
    return (total + diff) // 2


if __name__ == "__main__":
    print(solve())
