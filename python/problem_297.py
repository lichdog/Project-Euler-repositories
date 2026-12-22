"""Problem 297: Sum the numbers of terms in the Zeckendorf representations of all positive integers below 10^17.
Approach: Precompute the summatory function at Fibonacci numbers by splitting at the largest term, then recurse on the remainder for an arbitrary bound.
Answer: 2252639041804718029
"""
import bisect

def solve():
    bound = 10 ** 17
    fibs = [1, 2]
    while fibs[-1] < bound:
        fibs.append(fibs[-1] + fibs[-2])
    sums = [0, 1]  # sums[k] = total terms over 0 <= n < fibs[k]
    for k in range(2, len(fibs)):
        sums.append(sums[k - 1] + fibs[k - 2] + sums[k - 2])
    def rec(n):
        if n <= 1:
            return 0
        i = bisect.bisect_left(fibs, n)
        if i < len(fibs) and fibs[i] == n:
            return sums[i]
        f = fibs[i - 1]
        return sums[i - 1] + (n - f) + rec(n - f)
    return rec(bound)

if __name__ == "__main__":
    print(solve())
