"""Problem 144: Count reflections of a laser beam inside an elliptical mirror before it escapes through the top opening.
Approach: Reflect the direction vector in the ellipse normal at each hit and solve the quadratic for the next intersection.
Answer: 354
"""
def solve():
    x, y = 1.4, -9.6
    dx, dy = 1.4, -19.7
    hits = 0
    while True:
        hits += 1
        nx, ny = 8 * x, 2 * y
        factor = 2 * (dx * nx + dy * ny) / (nx * nx + ny * ny)
        dx, dy = dx - factor * nx, dy - factor * ny
        t = -2 * (4 * x * dx + y * dy) / (4 * dx * dx + dy * dy)
        x, y = x + t * dx, y + t * dy
        if y > 0 and -0.01 <= x <= 0.01:
            return hits
if __name__ == "__main__":
    print(solve())
