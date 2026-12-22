"""Problem 349: Number of black squares after 10^18 moves of Langton's ant.
https://projecteuler.net/problem=349
Approach: Simulate until the ant enters its period-104 highway, verify the black count increases by 12 per period over many periods, then extrapolate.
"""


def solve():
    target = 10**18
    start = 20_000 + (target - 20_000) % 104
    black = set()
    x = y = 0
    dx, dy = 0, 1
    counts = {}
    for step in range(1, 200_001):
        if (x, y) in black:
            black.remove((x, y))
            dx, dy = -dy, dx
        else:
            black.add((x, y))
            dx, dy = dy, -dx
        x += dx
        y += dy
        if step >= start and (step - start) % 104 == 0:
            counts[step] = len(black)
    steps = sorted(counts)
    increments = {counts[b] - counts[a] for a, b in zip(steps, steps[1:])}
    if increments != {12}:
        raise RuntimeError(f"highway not verified: increments {increments}")
    return counts[start] + 12 * ((target - start) // 104)


if __name__ == "__main__":
    print(solve())
