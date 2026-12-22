"""Problem 117: Count fillings of a row of fifty with grey squares and coloured tiles of lengths two, three, and four mixed together.
Approach: DP over the row length, appending a grey square or a tile of length two, three, or four.
Answer: 100808458960497
"""


def solve():
    counts = [0] * 51
    counts[0] = 1
    for n in range(1, 51):
        counts[n] = sum(counts[n - step] for step in (1, 2, 3, 4) if n >= step)
    return counts[50]


if __name__ == "__main__":
    print(solve())
