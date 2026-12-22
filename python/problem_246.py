"""Problem 246: Count lattice points outside a given ellipse from which the angle between the tangents exceeds 45 degrees.
Approach: Translate to the ellipse centre with semi-axes a and b. For a point (X, Y) set D=b^2 X^2+a^2 Y^2-a^2 b^2 and S=X^2+Y^2-a^2-b^2; outside the ellipse is D>0 and the tangent angle exceeds 45 degrees exactly when S<=0 or 4D>S^2. For each X the admissible |Y| form an interval whose end comes from solving 4D=S^2, adjusted by exact integer checks, minus the points inside the ellipse.
Answer: 810834388
"""
import math

def solve():
    a2 = 7500 ** 2
    b2 = 31_250_000

    def ok(x, y):
        d = b2 * x * x + a2 * y * y - a2 * b2
        if d <= 0:
            return False
        s = x * x + y * y - a2 - b2
        return s <= 0 or 4 * d > s * s

    x_max = math.isqrt(2 * a2 * a2 // (a2 - b2))
    total = 0
    for x in range(-x_max, x_max + 1):
        discriminant = 2 * a2 * a2 - (a2 - b2) * x * x
        if discriminant < 0:
            continue
        t = 3 * a2 + b2 - x * x + 2 * math.sqrt(discriminant)
        y_max = int(math.sqrt(max(t, 0.0)))
        while y_max >= 0 and not ok(x, y_max):
            y_max -= 1
        while ok(x, y_max + 1):
            y_max += 1
        if y_max < 0:
            continue
        count = 2 * y_max + 1
        if abs(x) < 7500:
            # Remove |Y| up to the ellipse boundary.
            y_ellipse = math.isqrt((a2 * b2 - b2 * x * x) // a2)
            while b2 * x * x + a2 * (y_ellipse + 1) ** 2 <= a2 * b2:
                y_ellipse += 1
            while b2 * x * x + a2 * y_ellipse ** 2 > a2 * b2:
                y_ellipse -= 1
            count -= 2 * y_ellipse + 1
        elif abs(x) == 7500:
            count -= 1
        total += count
    return total

if __name__ == "__main__":
    print(solve())
