"""Problem 235: Find r, to twelve decimal places, so that the sum of (900-3k)r^(k-1) for k=1..5000 equals -600000000000.
Approach: The sum is decreasing in r near the root, so bisect on [1, 1.01], evaluating the 5000-term sum directly with an iteratively updated power.
Answer: 1.002322108633
"""
def solve():
    target = -600_000_000_000

    def series(r):
        total = 0.0
        power = 1.0
        for k in range(1, 5001):
            total += (900 - 3 * k) * power
            power *= r
        return total

    lo, hi = 1.0, 1.01
    for _ in range(200):
        mid = (lo + hi) / 2
        if series(mid) < target:
            hi = mid
        else:
            lo = mid
    return f"{(lo + hi) / 2:.12f}"

if __name__ == "__main__":
    print(solve())
