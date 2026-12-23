"""Project Euler 819: expected absorption time of iterative sampling.
https://projecteuler.net/problem=819

Approach: run the process backwards: with k distinct ancestors, the next
ancestor count is the number of distinct labels in k uniform draws from
n labels.  Occupancy probabilities q_k(j) obey
q_{k+1}(j) = q_k(j) j/n + q_k(j-1) (n-j+1)/n, and first-step analysis
gives t_k = (1 + sum_{j<k} q_k(j) t_j) / (1 - q_k(k)) for the expected
remaining steps.  NumPy updates the occupancy row for k = 1..1000.

Answer: 1995.975556
"""
import numpy as np


def solve(n=1000):
    q = np.zeros(n + 1)
    q[0] = 1.0
    t = np.zeros(n + 1)
    j = np.arange(n + 1)
    for k in range(1, n + 1):
        qnew = q * j / n
        qnew[1:] += q[:-1] * (n - j[1:] + 1) / n
        q = qnew
        if k >= 2:
            t[k] = (1 + np.dot(q[1:k], t[1:k])) / (1 - q[k])
    out = f"{t[n]:.6f}"
    print(out)
    return out


if __name__ == "__main__":
    solve()
