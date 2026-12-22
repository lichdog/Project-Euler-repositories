"""Problem 116: Count fillings of a row of fifty using tiles of a single colour of length two, three, or four, summed over the colours.
Approach: For each tile length, DP over the row with grey squares and that tile, then subtract the all-grey filling.
Answer: 20492570929
"""


def solve():
    total = 0
    for tile in (2, 3, 4):
        counts = [0] * 51
        counts[0] = 1
        for n in range(1, 51):
            counts[n] = counts[n - 1] + (counts[n - tile] if n >= tile else 0)
        total += counts[50] - 1
    return total


if __name__ == "__main__":
    print(solve())
