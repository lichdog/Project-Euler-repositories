"""Problem 226: Find the area common to the region under the Blancmange curve and a given circle, to eight decimal places.
Approach: Subdivide dyadic intervals. On such an interval the curve is its chord plus a scaled copy of itself, giving exact integral and bounds; intervals wholly inside or outside the circle are settled directly and only ambiguous ones are split.
Answer: 0.11316017
"""
import math

def solve():
    radius = centre = 0.25

    def lower_integral(a, b):
        def antiderivative(x):
            u = x - centre
            return 0.5 * (u * math.sqrt(max(0.0, radius * radius - u * u))
                          + radius * radius * math.asin(u / radius))
        return 0.5 * (b - a) - (antiderivative(b) - antiderivative(a))

    total = 0.0
    # Stack of dyadic intervals [a, b] with the curve values at the ends.
    stack = [(0.0, 0.5, 0.0, 0.5)]
    while stack:
        a, b, ta, tb = stack.pop()
        width = b - a
        # The curve lies between its chord and the chord plus (2/3)*width,
        # since the Blancmange curve itself peaks at 2/3.
        curve_low = min(ta, tb)
        curve_high = max(ta, tb) + 2 * width / 3
        x_close = min(max(centre, a), b)
        x_far = a if abs(a - centre) > abs(b - centre) else b

        def lower(x):
            return 0.5 - math.sqrt(max(0.0, radius * radius - (x - centre) ** 2))

        def upper(x):
            return 0.5 + math.sqrt(max(0.0, radius * radius - (x - centre) ** 2))

        if curve_high <= lower(x_close):
            continue
        if curve_low >= lower(x_far) and curve_high <= upper(x_far):
            # Whole strip between the lower arc and the curve is inside.
            # Integral of the curve over a dyadic interval: trapezoid
            # plus width^2/2 from the scaled self-similar copy.
            total += (ta + tb) / 2 * width + width * width / 2 - lower_integral(a, b)
            continue
        if width < 1e-13:
            mid = (a + b) / 2
            t_mid = (ta + tb) / 2 + width / 2
            total += max(0.0, min(t_mid, upper(mid)) - lower(mid)) * width
            continue
        mid = (a + b) / 2
        t_mid = (ta + tb) / 2 + width / 2
        stack.append((a, mid, ta, t_mid))
        stack.append((mid, b, t_mid, tb))
    return f"{total:.8f}"

if __name__ == "__main__":
    print(solve())
