"""Problem 653: Distance travelled by a specified marble in a frictionless tube.
https://projecteuler.net/problem=653
Approach: Shrink each marble to a point by subtracting the diameter spacing
between successive marbles.  The shrunken points pass through each other,
reflect from the sealed end, and the k-th marble to leave does so when the
k-th shrunken point crosses a threshold raised by one diameter for each
marble already gone.  Hence the required distance is an order statistic of
explicit crossing distances for the pseudo-random starting positions.
"""


def distance(length, count, index):
    """d(length, count, index), with index counted from the west."""
    r = 6_563_116
    left_edge = 0
    points = []
    for j in range(1, count + 1):
        if j > 1:
            r = r * r % 32_745_673
        left_edge += (r % 1000) + 1 + (20 if j > 1 else 0)
        # Shrunken coordinate of this marble's left edge.
        y = left_edge - 20 * (j - 1)
        points.append((y, r <= 10_000_000))
    exits_before = count - index + 1  # this marble is the k-th to leave
    threshold = (length - 10) - 20 * (count - 1) + 20 * (exits_before - 1)
    crossing = sorted(
        threshold - y if eastward else threshold + y for y, eastward in points
    )
    return crossing[exits_before - 1]


def solve():
    return distance(1_000_000_000, 1_000_001, 500_001)


if __name__ == "__main__":
    print(solve())
