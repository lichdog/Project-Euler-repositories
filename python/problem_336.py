"""Problem 336: The 2011th lexicographic maximix arrangement of eleven carriages.
https://projecteuler.net/problem=336
Approach: Generate maximix arrangements backwards through Simon's suffix-reversal stages; at each stage the next carriage must be neither first nor last in the remaining suffix.
"""


def maximix(n, kth):
    letters = [chr(ord("A") + i) for i in range(n)]
    arrangements = []

    # Start from the final two carriages, which must be swapped, and undo
    # stages for carriages n-3, n-4, ..., 0.
    def undo(index, remaining):
        if index < 0:
            arrangements.append("".join(remaining))
            return
        m = len(remaining) + 1
        target = letters[index]
        for p in range(1, m - 1):
            # remaining = suffix[p+1:] + reverse(suffix[:p])
            suffix = [None] * m
            suffix[p] = target
            suffix[p + 1:] = remaining[:m - 1 - p]
            suffix[:p] = reversed(remaining[m - 1 - p:])
            undo(index - 1, suffix)

    undo(n - 3, [letters[-1], letters[-2]])
    arrangements.sort()
    return arrangements[kth - 1]


def solve():
    return maximix(11, 2011)


if __name__ == "__main__":
    print(solve())
