"""Problem 165: Count distinct true intersection points among 5000 pseudo-randomly generated line segments.
Approach: Test segment pairs in order of increasing minimum x with exact integer orientation signs, and store each intersection in reduced homogeneous coordinates.
Answer: 2868868
"""
from math import gcd
def solve():
    seed = 290797
    values = []
    for _ in range(20000):
        seed = seed * seed % 50515093
        values.append(seed % 500)
    segments = [(values[i], values[i + 1], values[i + 2], values[i + 3])
                for i in range(0, 20000, 4)]
    segments.sort(key=lambda s: min(s[0], s[2]))
    count = len(segments)
    x1 = [s[0] for s in segments]
    y1 = [s[1] for s in segments]
    dx = [s[2] - s[0] for s in segments]
    dy = [s[3] - s[1] for s in segments]
    min_x = [min(s[0], s[2]) for s in segments]
    max_x = [max(s[0], s[2]) for s in segments]
    min_y = [min(s[1], s[3]) for s in segments]
    max_y = [max(s[1], s[3]) for s in segments]
    points = set()
    add = points.add
    for i in range(count):
        xi, yi, rx, ry = x1[i], y1[i], dx[i], dy[i]
        limit_x, low_y, high_y = max_x[i], min_y[i], max_y[i]
        for j in range(i + 1, count):
            if min_x[j] > limit_x:
                break
            if max_y[j] < low_y or min_y[j] > high_y:
                continue
            sx, sy = dx[j], dy[j]
            cross_rs = rx * sy - ry * sx
            if cross_rs == 0:
                continue
            wx, wy = x1[j] - xi, y1[j] - yi
            orient = rx * wy - ry * wx
            if orient == 0 or orient + cross_rs == 0 or (orient > 0) == (orient + cross_rs > 0):
                continue
            cross_sw = sx * wy - sy * wx
            if cross_sw == 0 or cross_sw + cross_rs == 0 or (cross_sw > 0) == (cross_sw + cross_rs > 0):
                continue
            x = xi * cross_rs - cross_sw * rx
            y = yi * cross_rs - cross_sw * ry
            denom = cross_rs
            if denom < 0:
                x, y, denom = -x, -y, -denom
            g = gcd(gcd(x, y), denom)
            add((x // g, y // g, denom // g))
    return len(points)
if __name__ == "__main__":
    print(solve())
