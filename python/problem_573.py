"""Problem 573: Expected starting number of the winner in an unfair race.
https://projecteuler.net/problem=573
Approach: A ballot argument gives the winning probability of runner k as a binomial probability at its mean divided by k, so the expectation is a sum of such probabilities with a simple term ratio.
"""
import numpy as np


def solve(n=1_000_000):
    if n == 1:
        return "1.0000"
    # T_k = C(n,k) (k/n)^k (1-k/n)^(n-k) for k < n, and T_n = 1.
    # T_{k+1}/T_k = (1+1/k)^k (1-1/(n-k))^(n-k-1).
    k = np.arange(1, n - 1, dtype=np.float64)
    log_ratio = k * np.log1p(1.0 / k) + (n - k - 1) * np.log1p(-1.0 / (n - k))
    log_t1 = (n - 1) * np.log1p(-1.0 / n)
    log_terms = log_t1 + np.concatenate(([0.0], np.cumsum(log_ratio)))
    total = float(np.sum(np.exp(log_terms))) + 1.0
    return f"{total:.4f}"


if __name__ == "__main__":
    print(solve())
