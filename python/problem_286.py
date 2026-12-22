"""Problem 286: Find the parameter q for which fifty shots, with distance-dependent success chances, give exactly twenty points with probability 0.02.
Approach: A knapsack-style dynamic program gives the score distribution for any q; the probability of twenty points decreases with q, so bisection pins it down.
Answer: 52.6494571953
"""

def _prob20(q):
    dp = [0.0] * 51
    dp[0] = 1.0
    for x in range(1, 51):
        p = 1 - x / q
        ndp = [0.0] * 51
        for s in range(x):
            ndp[s] += dp[s] * (1 - p)
            ndp[s + 1] += dp[s] * p
        dp = ndp
    return dp[20]

def solve():
    lo, hi = 50.0, 200.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if _prob20(mid) > 0.02:
            lo = mid
        else:
            hi = mid
    return f"{(lo + hi) / 2:.10f}"

if __name__ == "__main__":
    print(solve())
