"""Project Euler 874: Maximal Prime Score.
https://projecteuler.net/problem=874

Summary: maximal prime score for k=7000 and list length p(7000).
Approach: start from all entries equal to k-1 and reduce entries by a total
of D, where D must be congruent to -n modulo k.  The smallest such D is
optimal because any larger reduction can be partially undone to raise the
score.  Splitting D unit reductions among entries to minimise the loss is
an unbounded knapsack over reduction depths with costs
L(d)=p(k-1)-p(k-1-d), solved by DP with numpy minima.  This reproduces
M(2,5)=14.
Answer: 4992775389
"""

import numpy as np


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(limit + 1) if sieve[i]]


def maximal_score(k):
    primes = primes_upto(200_000)
    n = primes[k]          # p(k), the (k+1)-th prime
    p_max = primes[k - 1]  # p(k-1)
    total_reduction = (-n) % k
    loss = np.zeros(total_reduction + 1, dtype=np.int64)
    for d in range(1, total_reduction + 1):
        loss[d] = p_max - primes[k - 1 - d]
    dp = np.zeros(total_reduction + 1, dtype=np.int64)
    for t in range(1, total_reduction + 1):
        dp[t] = np.min(dp[t - 1::-1] + loss[1:t + 1])
    return n * p_max - int(dp[total_reduction])


def solve():
    assert maximal_score(2) == 14
    ans = maximal_score(7000)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
