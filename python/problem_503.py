"""Problem 503: Optimal stopping score for the card game with n = 10^6.
https://projecteuler.net/problem=503
Approach: At a stage with t cards already seen, the current card's rank among the t+1 seen cards is uniform and independent of the past; stopping has expected value (n+1)r/(t+2) for rank r, while continuing has a value depending only on t.  Scanning t backwards, the mean of the pointwise minimum is evaluated in O(1) per stage from the stopping threshold.
"""
import numpy as np


def expected(n):
    # continuation = expected optimal value from the next stage onward,
    # averaged over the (uniform) rank of the next card.  On the last
    # stage (t = n-1) stopping is forced, with mean (n+1)/2.
    continuation = np.longdouble(n + 1) / 2
    for t in range(n - 2, -1, -1):
        # Ranks r = 1..t+1; stop iff (n+1)r/(t+2) <= continuation.
        k = int(continuation * (t + 2) / (n + 1))
        while k < t + 1 and np.longdouble(n + 1) * (k + 1) / (t + 2) <= continuation:
            k += 1
        while k > 0 and np.longdouble(n + 1) * k / (t + 2) > continuation:
            k -= 1
        stop_sum = np.longdouble(n + 1) / (t + 2) * k * (k + 1) / 2
        continuation = (stop_sum + (t + 1 - k) * continuation) / (t + 1)
    return continuation


def solve(n=10**6):
    return f"{expected(n):.10f}"


if __name__ == "__main__":
    print(solve())
