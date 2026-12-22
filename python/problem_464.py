"""Problem 464: Count of intervals up to twenty million in which the numbers with mobius value 1 and -1 are in ratio between 99:100 and 100:99.
https://projecteuler.net/problem=464
Approach: With M the Mertens function and Q the squarefree counting function, an interval [a,b] is good exactly when the prefix points A_i=Q(i)-199M(i) and B_i=Q(i)+199M(i) both increase from i=a-1 to i=b.  Bad pairs are therefore precisely the inversions of A plus the inversions of B (both cannot decrease at once, since A_i+B_i=2Q(i) is nondecreasing).  Mobius values come from a NumPy sieve, and inversion counts are recovered from Kendall's tau discordant-pair count.
Answer: {ans}
"""
import math
import numpy as np
from scipy.stats import kendalltau

def _mobius(limit):
    mu = np.ones(limit + 1, dtype=np.int8)
    mu[0] = 0
    residual = np.arange(limit + 1, dtype=np.int64)
    root = int(limit ** 0.5)
    is_prime = bytearray(b"\x01") * (root + 1)
    is_prime[0:2] = b"\x00\x00"
    for i in range(2, int(root ** 0.5) + 1):
        if is_prime[i]:
            is_prime[i * i:root + 1:i] = b"\x00" * ((root - i * i) // i + 1)
    for p in range(2, root + 1):
        if not is_prime[p]:
            continue
        mu[p::p] *= -1
        mu[p * p::p * p] = 0
        power = p
        while power <= limit:
            residual[power::power] //= p
            if power > limit // p:
                break
            power *= p
    # Any remaining residual above 1 is a single prime factor above root.
    mu[residual > 1] *= -1
    return mu

def _inversions(x):
    n = len(x)
    total = n * (n - 1) // 2
    _, counts = np.unique(x, return_counts=True)
    ties = int((counts * (counts - 1) // 2).sum())
    tau = kendalltau(x, np.arange(n)).statistic
    discordant = ((total - ties) - tau * math.sqrt((total - ties) * total)) / 2
    return int(round(discordant))

def solve(n=20000000):
    mu = _mobius(n)
    q = np.cumsum(np.abs(mu.astype(np.int64)))
    m = np.cumsum(mu.astype(np.int64))
    a = q - 199 * m
    b = q + 199 * m
    return (n + 1) * n // 2 - _inversions(a) - _inversions(b)

if __name__ == "__main__":
    print(solve())
