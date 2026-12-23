"""
Project Euler 737: Coin Loops
https://projecteuler.net/problem=737

Coins of radius 1 have centres on a unit circle around a vertical
line, each rotated as far as possible from the one below while the
stack stays balanced; find how many coins first accumulate 2020
full turns of rotation.

Approach: build the stack from the top down.  When a new coin is
added underneath m coins, balance requires the centre of mass of
those m coins to lie in the new coin's disc, and the new coin is
rotated until that centre of mass is exactly on its rim.  Writing
u_m for the sum of the m centres rotated so the bottom centre is 1,
tightness gives |u_m|^2 = m * H_m (H_m harmonic), and the rotation
increment when passing from m to m+1 coins is the explicit quantity
    theta_m = delta_m - asin(sqrt(H_m / m) / 2),
where delta_m = pi/2 - arg(u_m) is itself an explicit arctangent in
H_{m-1}.  This reproduces the given 31, 154 and 6947 coins for one,
two and ten loops.  The increments are a smooth function of m, so
after summing the first 10^5 directly the tail sum is evaluated by
Euler-Maclaurin summation, the integral being done by Simpson
quadrature after the substitution m = e^t; the error is
orders of magnitude below one increment at the crossing, which is
then located by Newton iteration and a direct neighbour check.

Answer: 757794899
"""

import math

GAMMA = 0.5772156649015328606
DIRECT = 100_000


def harmonic(m: float) -> float:
    return math.log(m) + GAMMA + 1 / (2 * m) - 1 / (12 * m * m)


def delta(m: float) -> float:
    """pi/2 - arg(u_m) for m >= 2, using H_{m-1}."""
    h = harmonic(m - 1)
    return math.atan((1 + h / 2) / math.sqrt((m - 1) * h - h * h / 4))


def theta(m: float) -> float:
    """Rotation increment when the (m+1)-th coin is added below."""
    h = harmonic(m)
    d = math.pi / 2 if m == 1 else delta(m)
    return d - math.asin(0.5 * math.sqrt(h / m))


def direct_prefix(limit: int):
    """Exact cumulative angles Theta_n for n <= limit, by recurrence."""
    angles = [0.0, 0.0]  # Theta_1 = 0; index by number of coins
    h = 1.0  # H_m
    total = 0.0
    for m in range(1, limit):
        d = math.pi / 2 if m == 1 else delta_exact(m, h_prev)
        total += d - math.asin(0.5 * math.sqrt(h / m))
        angles.append(total)
        h_prev = h
        h += 1.0 / (m + 1)
    return angles


def delta_exact(m: int, h_prev: float) -> float:
    return math.atan(
        (1 + h_prev / 2) / math.sqrt((m - 1) * h_prev - h_prev * h_prev / 4)
    )


PREFIX = direct_prefix(DIRECT)
BASE = PREFIX[DIRECT]  # sum of theta_m for m = 1 .. DIRECT-1


def _integrand(t: float) -> float:
    m = math.exp(t)
    return theta(m) * m


def _simpson(a: float, b: float, panels: int = 20000) -> float:
    """Composite Simpson rule; the integrand is smooth and the panel
    width below 5e-4 makes the error far below 10^-9."""
    h = (b - a) / panels
    total = _integrand(a) + _integrand(b)
    for i in range(1, panels):
        total += (4 if i % 2 else 2) * _integrand(a + i * h)
    return total * h / 3


def total_angle(n: int) -> float:
    """Cumulative rotation Theta_n of an n-coin stack."""
    if n <= DIRECT:
        return PREFIX[n]
    a, b = math.log(DIRECT), math.log(n - 1)
    integral = _simpson(a, b)
    # Euler-Maclaurin: sum_{m=DIRECT}^{n-1} theta(m)
    #   = integral + (theta(DIRECT) + theta(n-1)) / 2 + O(theta'),
    # and theta' is below 10^-9 in this range.
    return BASE + integral + (theta(DIRECT) + theta(n - 1)) / 2


def coins_for_loops(k: int) -> int:
    target = 2 * math.pi * k
    if target <= BASE:
        n = 2
        while PREFIX[n] <= target:
            n += 1
        return n
    # Newton iteration: Theta_{n+1} - Theta_n = theta_n is tiny and
    # slowly varying, so a few steps from a rough estimate suffice;
    # the final neighbours are checked directly.
    n = int((target / 2) ** 2 * 20)
    for _ in range(20):
        diff = target - total_angle(n)
        step = int(diff / theta(n))
        if step == 0:
            break
        n += step
    while total_angle(n) <= target:
        n += 1
    while total_angle(n - 1) > target:
        n -= 1
    return n


def solve() -> int:
    assert coins_for_loops(1) == 31
    assert coins_for_loops(2) == 154
    assert coins_for_loops(10) == 6947
    answer = coins_for_loops(2020)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
