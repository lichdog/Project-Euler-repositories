"""Problem 695: Random Rectangles.
https://projecteuler.net/problem=695
Approach: Order the three points by x-coordinate with gaps u, v, and by
y-coordinate similarly. Conditioning on which point is middle in each
ordering reduces the expected second-largest rectangle area to two double
integrals over the unit square: (1/4) int max(xi*eta, (1-xi)(1-eta)) = 5/48
when the middle points coincide, and (1/4) int median(xi*eta, 1-xi, 1-eta)
otherwise, combined with weights 1/3 and 2/3. Evaluating the integrals in
closed form gives -41/144 - ln(2)/3 + ln(3+sqrt(5))/6 + 11 sqrt(5)/72.
"""

import math


def solve():
    value = (
        -41.0 / 144.0
        - math.log(2.0) / 3.0
        + math.log(3.0 + math.sqrt(5.0)) / 6.0
        + 11.0 * math.sqrt(5.0) / 72.0
    )
    return f"{value:.10f}"


if __name__ == "__main__":
    print(solve())
