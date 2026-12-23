"""
Project Euler 761: Runner and Swimmer
https://projecteuler.net/problem=761

Critical runner speed for a regular hexagonal pool, with the
swimmer starting at the centre and the runner at the midpoint of a
side, rounded to 8 decimal places.

Approach: by symmetry the extremal play is described by a single
angle alpha, with critical speed V = sec(alpha): the swimmer first
moves out to the circle on which their angular speed matches the
runner's, maintaining maximal angular separation, and then dashes
for the boundary.  For a regular n-gon the geometry of the final
dash, which crosses two side-directions of the hexagon, gives the
branch equation cos(2*alpha - pi/3) = -1/8 for n = 6.  The same
analysis gives cos(2*alpha - pi/4) = -3*sqrt(2)/10 for the square,
hence V = 5.78859314, and tan(alpha) - alpha = pi in the circular
limit, hence V = 4.60333885, matching the values in the statement.
Solving the hexagon equation with alpha in (pi/3, pi/2) gives the
answer below.

Answer: 5.05505046
"""

import mpmath as mp
from decimal import Decimal, ROUND_HALF_UP

mp.mp.dps = 50


def critical_speed_hexagon() -> mp.mpf:
    alpha = (mp.pi / 3 + mp.acos(mp.mpf(-1) / 8)) / 2
    return 1 / mp.cos(alpha)


def solve() -> str:
    value = Decimal(mp.nstr(critical_speed_hexagon(), 30))
    answer = str(value.quantize(Decimal("0.00000001"), rounding=ROUND_HALF_UP))
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
