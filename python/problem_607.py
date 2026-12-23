"""Problem 607: Fastest crossing of a diagonal marsh with five strips of
decreasing speed, rounded to ten decimal places.
https://projecteuler.net/problem=607
Approach: The strip boundaries are parallel, so by Snell's law
sin(theta_i)/v_i is a common constant s across all seven regions (normal
terrain, five marsh strips, normal terrain), where theta_i is measured
from the boundary normal. The sideways displacement in region i is
h_i*tan(theta_i) with h_i its thickness along the normal; s is found by
bisection so the total sideways displacement matches the A-to-B vector,
then the travel time is summed. Decimal arithmetic keeps the rounding safe.
"""
from decimal import Decimal, getcontext

getcontext().prec = 50


def shortest_time():
    sqrt2 = Decimal(2).sqrt()
    # Thicknesses along the boundary normal: the marsh is 50 wide centred
    # on the midpoint of AB, and A and B are 100/sqrt(2) apart along the
    # normal direction.
    outer = Decimal(50) / sqrt2 - 25
    thicknesses = [outer] + [Decimal(10)] * 5 + [outer]
    speeds = [10, 9, 8, 7, 6, 5, 10]
    target = Decimal(100) / sqrt2

    def sideways(s):
        total = Decimal(0)
        for h, v in zip(thicknesses, speeds):
            sin_theta = v * s
            cos_theta = (1 - sin_theta * sin_theta).sqrt()
            total += h * sin_theta / cos_theta
        return total

    lo, hi = Decimal(0), Decimal("0.099999999999")
    for _ in range(200):
        mid = (lo + hi) / 2
        if sideways(mid) < target:
            lo = mid
        else:
            hi = mid
    s = (lo + hi) / 2
    time = Decimal(0)
    for h, v in zip(thicknesses, speeds):
        sin_theta = v * s
        cos_theta = (1 - sin_theta * sin_theta).sqrt()
        time += h / (v * cos_theta)
    return time


def solve():
    return f"{shortest_time():.10f}"


if __name__ == "__main__":
    print(solve())
