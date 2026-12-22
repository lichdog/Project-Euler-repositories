"""Problem 114: Count the ways to fill a row of fifty with grey squares and red blocks of at least three, separated by grey.
Approach: Dynamic programming on row length: start with a grey square, or with a red block followed by a grey square or the end of the row.
Answer: 16475640049
"""


def ways(length, minimum_block):
    counts = [0] * (length + 1)
    counts[0] = 1
    for n in range(1, length + 1):
        counts[n] = counts[n - 1]
        for block in range(minimum_block, n + 1):
            rest = n - block
            counts[n] += 1 if rest == 0 else counts[rest - 1]
    return counts[length]


def solve():
    return ways(50, 3)


if __name__ == "__main__":
    print(solve())
