"""Problem 115: Find the least row length for which blocks of at least fifty give over a million fillings.
Approach: Extend the same length DP used for separated blocks until the count first exceeds one million.
Answer: 168
"""


def solve():
    counts = [1]
    n = 0
    while counts[-1] <= 10 ** 6:
        n += 1
        total = counts[n - 1]
        for block in range(50, n + 1):
            rest = n - block
            total += 1 if rest == 0 else counts[rest - 1]
        counts.append(total)
    return n


if __name__ == "__main__":
    print(solve())
