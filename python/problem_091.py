"""Problem 91: Count right triangles with vertices at the origin and two lattice points in a 50x50 grid.
Approach: Enumerate unordered point pairs and test the three dot products for a right angle.
Answer: 14234
"""
def solve():
    points = [(x, y) for x in range(51) for y in range(51) if x or y]
    count = 0
    for i, (x1, y1) in enumerate(points):
        for x2, y2 in points[i + 1:]:
            if (x1 * x2 + y1 * y2 == 0 or x1 * (x1 - x2) + y1 * (y1 - y2) == 0
                    or x2 * (x2 - x1) + y2 * (y2 - y1) == 0):
                count += 1
    return count
if __name__ == "__main__":
    print(solve())
