"""Optimal guessing probability with 51 students of known lie rates.

https://projecteuler.net/problem=898

Approach: by Bayes, the optimal guess is determined by the sign
of the log-likelihood ratio sum.  A student who lies with
probability p contributes +-a towards the truth, where
a = |log((1-p)/p)|, with the + sign (evidence for the true
outcome) having probability max(p, 1-p).  The student with
p = 1/2 contributes nothing, and the remaining 50 form 25 pairs
with equal a and q = max(p, 1-p); each pair contributes
+2a, 0 or -2a with probabilities q^2, 2q(1-q), (1-q)^2.
Meet-in-the-middle: enumerate all 3^12 and 3^13 partial sums of
the two halves, sort one half, and use prefix probabilities with
binary search to get P(total > 0) + (1/2) P(total = 0) exactly
(up to floating-point rounding, far below 10^-12 here; the result
is unchanged for tie tolerances between 0 and 10^-9).
The stated example (20/40/60/80 percent) gives 0.832.

Answer: 0.9861343531
"""
import math

import numpy as np


def _enumerate(pairs):
    sums = np.zeros(1)
    probs = np.ones(1)
    for a, q in pairs:
        sums = np.concatenate([sums + 2 * a, sums, sums - 2 * a])
        probs = np.concatenate(
            [probs * q * q, probs * 2 * q * (1 - q), probs * (1 - q) ** 2]
        )
    return sums, probs


def probability(pairs):
    half = len(pairs) // 2
    s1, p1 = _enumerate(pairs[:half])
    s2, p2 = _enumerate(pairs[half:])
    order = np.argsort(s2)
    s2, p2 = s2[order], p2[order]
    prefix = np.concatenate([[0.0], np.cumsum(p2)])
    eps = 1e-12
    hi = np.searchsorted(s2, -s1 + eps, side="right")
    lo = np.searchsorted(s2, -s1 - eps, side="left")
    return float(np.sum(p1 * ((1 - prefix[hi]) + 0.5 * (prefix[hi] - prefix[lo]))))


def solve():
    example = [(math.log(4), 0.8), (math.log(1.5), 0.6)]
    assert abs(probability(example) - 0.832) < 1e-12
    pairs = [(math.log((50 + j) / (50 - j)), (50 + j) / 100) for j in range(1, 26)]
    return f"{probability(pairs):.10f}"


if __name__ == "__main__":
    print(solve())
