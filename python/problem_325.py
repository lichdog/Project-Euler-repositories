"""Problem 325: Sum of x+y over losing stone-game configurations with y <= 10^16, modulo 7^10. https://projecteuler.net/problem=325
Approach: This Euclid game is losing exactly when y/x is below the golden ratio.  Summing over x reduces to power sums of floor(x/phi), which are evaluated by a lattice-point reciprocity recursion in O(log N) steps with exact integer arithmetic.
Answer: 54672965
"""
from functools import lru_cache
from math import isqrt

def _floor_alpha(x):
    """floor(x / phi) = floor(x*(sqrt(5)-1)/2), exactly."""
    return (isqrt(5 * x * x) - x) // 2

@lru_cache(maxsize=None)
def _power_sums(x):
    """(sum g, sum i*g(i), sum g(i)^2) for i=1..x, g(i)=floor(i/phi)."""
    if x <= 1:
        return (0, 0, 0)
    y = _floor_alpha(x)
    a_y, b_y, c_y = _power_sums(y)
    # Reciprocity: count lattice points (i, j) with 1<=j<=g(i) by rows.
    # Row j has i = floor(phi*j)+1 .. x, and floor(phi*j) = j + g(j).
    a = x * y - y * (y + 1) // 2 - a_y
    sum_f = y * (y + 1) // 2 + a_y
    sum_f2 = y * (y + 1) * (2 * y + 1) // 6 + 2 * b_y + c_y
    b = (y * x * (x + 1) - (sum_f2 + sum_f)) // 2
    c = x * y * y - (
        2 * y * (y + 1) * (2 * y + 1) // 6 - y * (y + 1) // 2
    ) - (2 * b_y - a_y)
    return (a, b, c)

def _sum_losing(n):
    x0 = _floor_alpha(n)  # x <= x0 have floor(phi*x) <= n
    a, b, c = _power_sums(x0)
    # For x <= x0 the contribution simplifies to (A + 4B + C)/2.
    total = (a + 4 * b + c) // 2
    # For x > x0, y runs to n; sum over the gap m = n - x.
    m = n - x0
    # Sum_{gap=0}^{m-1} gap*(4n+1-3*gap)/2.
    total += (
        (4 * n + 1) * (m - 1) * m // 2
        - 3 * (m - 1) * m * (2 * m - 1) // 6
    ) // 2
    return total

def solve():
    return _sum_losing(10 ** 16) % 7 ** 10

if __name__ == "__main__":
    print(solve())
