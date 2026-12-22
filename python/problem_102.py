"""Problem 102: Count how many of the given triangles contain the origin.
Approach: The origin is inside exactly when the three edge cross products against the origin all have the same sign.
Answer: 228
"""
from pathlib import Path


def solve():
    path = Path(__file__).resolve().parent / "data" / "0102_triangles.txt"
    count = 0
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        x1, y1, x2, y2, x3, y3 = map(int, line.split(","))
        crosses = (
            x1 * y2 - y1 * x2,
            x2 * y3 - y2 * x3,
            x3 * y1 - y3 * x1,
        )
        if all(c > 0 for c in crosses) or all(c < 0 for c in crosses):
            count += 1
    return count


if __name__ == "__main__":
    print(solve())
