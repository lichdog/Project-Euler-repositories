"""Problem 328: Sum of optimal worst-case costs for searching for a hidden number up to 200000.
https://projecteuler.net/problem=328
Approach: For an interval of length L starting at s, the optimal cost is alpha_L*s+beta_L for s beyond a threshold T_L, where alpha_L=floor(log2 L); beta_L and T_L are computed recursively over splits, then C(n) is built by choosing the first guess, tracking the optimal right-interval length with hierarchical lookahead.
"""
import numpy as np


def interval_parameters(limit):
    alpha = np.empty(limit + 1, dtype=np.int64)
    alpha[0] = -1
    for length in range(1, limit + 1):
        alpha[length] = length.bit_length() - 1
    beta = np.zeros(limit + 1, dtype=np.int64)
    threshold = np.ones(limit + 1, dtype=np.int64)
    indices = np.arange(limit + 1, dtype=np.int64)
    for length in range(2, limit + 1):
        a = int(alpha[length])
        lo = max(0, length - (1 << a))
        hi = min(length - 1, (1 << a) - 1)
        k = indices[lo:hi + 1]
        r = length - 1 - k
        left = np.where(alpha[k] == a - 1, beta[k], -10**15)
        right = np.where(alpha[r] == a - 1, beta[r] + alpha[r] * (k + 1), -10**15)
        candidates = k + np.maximum(left, right)
        best = int(np.argmin(candidates))
        beta[length] = candidates[best]
        best_k = int(k[best])
        best_r = length - 1 - best_k
        thr = 1
        if best_k >= 2:
            thr = max(thr, int(threshold[best_k]))
        if best_r >= 2:
            thr = max(thr, int(threshold[best_r]) - (best_k + 1))
        if alpha[best_k] < a - 1:
            num = int(beta[best_k] - (beta[length] - best_k))
            den = (a - 1) - int(alpha[best_k])
            if num > 0:
                thr = max(thr, (num + den - 1) // den)
        if alpha[best_r] < a - 1:
            num = int(beta[best_r] + alpha[best_r] * (best_k + 1) - (beta[length] - best_k))
            den = (a - 1) - int(alpha[best_r])
            if num > 0:
                thr = max(thr, (num + den - 1) // den)
        # Splits whose subproblem has alpha at least a cannot beat the
        # claimed value once s is large enough; bound that threshold
        # using the asymptotic lower bounds for the subproblems.
        ranges = []
        if length - 1 >= (1 << a):
            ranges.append((1 << a, length - 1))
        if length - 1 - (1 << a) >= 0:
            ranges.append((0, length - 1 - (1 << a)))
        for lo2, hi2 in ranges:
            if lo2 > hi2:
                continue
            k2 = indices[lo2:hi2 + 1]
            r2 = length - 1 - k2
            mask = alpha[k2] >= a
            if mask.any():
                num = beta[length] - k2[mask] - beta[k2[mask]]
                den = 1 + alpha[k2[mask]] - a
                positive = num > 0
                if positive.any():
                    thr = max(thr, int(np.max((num[positive] + den[positive] - 1) // den[positive])))
            mask = alpha[r2] >= a
            if mask.any():
                num = beta[length] - k2[mask] - beta[r2[mask]] - alpha[r2[mask]] * (k2[mask] + 1)
                den = 1 + alpha[r2[mask]] - a
                positive = num > 0
                if positive.any():
                    thr = max(thr, int(np.max((num[positive] + den[positive] - 1) // den[positive])))
        threshold[length] = thr
    return alpha.tolist(), beta.tolist(), threshold.tolist()


def costs(n_max):
    # The optimal right-interval length at n=200000 is below 16384.
    alpha, beta, threshold = interval_parameters(16383)
    C = [0] * (n_max + 1)
    length = 3

    def value(n, right_length):
        guess = n - right_length
        if right_length <= 1:
            return guess + (C[guess - 1] if guess >= 1 else 0)
        if guess + 1 < threshold[right_length]:
            return 10**18
        return guess + max(C[guess - 1], alpha[right_length] * (guess + 1) + beta[right_length])

    lookahead_cache = {}

    def lookahead(current):
        if current not in lookahead_cache:
            candidates = set()
            for power in range(3, 15):
                step = 1 << power
                above = ((current + 1) // step + 1) * step - 1
                below = ((current) // step) * step - 1
                if above <= 16383:
                    candidates.add(above)
                if below >= 3:
                    candidates.add(below)
            lookahead_cache[current] = candidates
        return lookahead_cache[current]

    for n in range(2, n_max + 1):
        if n < 10:
            C[n] = min(value(n, right_length) for right_length in range(n))
            continue
        if length >= n:
            length = n - 1
        improved = True
        while improved:
            improved = False
            while length + 4 < n and value(n, length + 4) <= value(n, length):
                length += 4
                improved = True
            while length - 4 >= 3 and value(n, length - 4) < value(n, length):
                length -= 4
                improved = True
            best_value, best_length = min(
                (value(n, candidate), candidate)
                for candidate in lookahead(length) | {length}
                if candidate < n
            )
            if best_length != length and best_value < value(n, length):
                length = best_length
                improved = True
        C[n] = min(
            value(n, candidate)
            for candidate in range(max(0, length - 3), min(n, length + 4))
        )
    return C


def solve():
    return sum(costs(200_000))


if __name__ == "__main__":
    print(solve())
