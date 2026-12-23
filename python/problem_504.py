"""Problem 504: Axis quadrilaterals with a square number of interior lattice points, m = 100.
https://projecteuler.net/problem=504
Approach: Pick's theorem gives the interior count from (a+c)(b+d)/2 minus half the sum of the four edge gcds, plus one; evaluate all quadruples with NumPy broadcasting in blocks.
"""
import numpy as np


def count(m):
    vals = np.arange(1, m + 1)
    gcd = np.gcd(vals[:, None], vals[None, :])  # gcd[x-1, y-1]
    squares = np.zeros(2 * m * m + 2, dtype=bool)
    r = 1
    while r * r < len(squares):
        squares[r * r] = True
        r += 1
    total = 0
    # Block over (a, c); inside, broadcast over (b, d).
    for a in range(1, m + 1):
        for c in range(1, m + 1):
            # interior = ((a+c)(b+d) - gcd(a,b)-gcd(b,c)-gcd(c,d)-gcd(d,a))//2 + 1
            bd_sum = vals[:, None] + vals[None, :]          # b + d
            edge = (gcd[a - 1][:, None] + gcd[:, c - 1][:, None]
                    + gcd[c - 1][None, :] + gcd[:, a - 1][None, :])
            interior = ((a + c) * bd_sum - edge) // 2 + 1
            total += int(squares[interior].sum())
    return total


def solve(m=100):
    return count(m)


if __name__ == "__main__":
    print(solve())
