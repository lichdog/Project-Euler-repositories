"""Problem 996: Number F(123,4567891) of possible overtake-count tuples, modulo 1234567891.
Approach: Dummy matches pad any shorter swap sequence, so count tuples c
from closed adjacent-swap walks of even length <=k.  A player who never
overtakes never moves and separates the board, so c splits into blocks of
positive entries separated by zeros.  Inside a block the sum is even and
each entry is at most half the block sum (a player moves up as often as
down, and pair-swap counts give a multigraph with degrees c); these
conditions are also sufficient by an induction on the sum using adjacent
double swaps and three-player cycles, and were verified against brute-force
walk enumeration for n<=6, k<=10 during development.  A block of length m
and sum 2t therefore has C(2t-1,m-1)-m*C(t-1,m-1) possibilities
(inclusion-exclusion on an entry exceeding t).  Summing the block
generating function gives a rational generating function T(x,u) for
sequences by length x and half-sum u; its coefficients up to half-sum 400
are computed from the denominator recurrence, F(3,4) and F(12,34) are
asserted, and the cumulative count at fixed length 123 is a degree-123
polynomial in the half-sum bound on odd values, interpolated at
4567891//2 modulo the prime 1234567891.
Answer: 137726405
Link: https://projecteuler.net/problem=996
"""

MOD = 1234567891

# T(x,u) = NUM/DEN as formal power series, derived in the docstring from
# B(x,u) = x*(u(1+x)/(1-u(1+x)^2) - u/(1-u(1+x)) - x u^2/(1-u(1+x))^2)
# and T = (1+B)/(1-x-xB).  Keys are (power of x, power of u).
DEN = {
    (0, 0): 1, (0, 1): -3, (0, 2): 3, (0, 3): -1,
    (1, 0): -1, (1, 1): -1, (1, 2): 5, (1, 3): -3,
    (2, 1): 3, (2, 2): -1, (2, 3): -2,
    (3, 2): -3, (3, 3): 1,
    (4, 2): -1, (4, 3): 1,
}
NUM = {
    (0, 0): 1, (0, 1): -3, (0, 2): 3, (0, 3): -1,
    (1, 1): -4, (1, 2): 8, (1, 3): -4,
    (2, 2): 5, (2, 3): -5,
    (3, 2): 1, (3, 3): -2,
}


def coefficients(n_max, t_max):
    """T[n][t] = tuples of length n with overtake sum exactly 2t."""
    table = [[0] * (t_max + 1) for _ in range(n_max + 1)]
    den_terms = [(dx, dt, c) for (dx, dt), c in DEN.items()
                 if (dx, dt) != (0, 0)]
    for n in range(n_max + 1):
        for t in range(t_max + 1):
            value = NUM.get((n, t), 0)
            for dx, dt, c in den_terms:
                if n >= dx and t >= dt:
                    value -= c * table[n - dx][t - dt]
            table[n][t] = value % MOD
    return table


def interpolate(points, x_value):
    total = 0
    for i, (xi, yi) in enumerate(points):
        num = 1
        den = 1
        for j, (xj, _) in enumerate(points):
            if i == j:
                continue
            num = num * (x_value - xj) % MOD
            den = den * (xi - xj) % MOD
        total = (total + yi * num * pow(den, MOD - 2, MOD)) % MOD
    return total


def solve():
    table = coefficients(123, 400)
    assert sum(table[3][:3]) % MOD == 8
    assert sum(table[12][:18]) % MOD == 2457178250 % MOD
    cumulative = []
    running = 0
    for t in range(401):
        running = (running + table[123][t]) % MOD
        cumulative.append(running)
    points = [(t, cumulative[t]) for t in range(1, 400, 2)][:124]
    # The interpolating polynomial also predicts later computed values.
    for t in (249, 301, 399):
        assert interpolate(points, t) == cumulative[t]
    return interpolate(points, 4567891 // 2)


if __name__ == "__main__":
    print(solve())
