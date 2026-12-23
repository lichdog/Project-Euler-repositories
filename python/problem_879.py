"""Count touch-screen passwords on a 4x4 grid of spots.

https://projecteuler.net/problem=879

Approach: a password is exactly a sequence of distinct spots in
which every intermediate spot lying on the segment between two
consecutive spots has already appeared earlier (otherwise tracing
that segment would insert it).  So count Hamiltonian-style paths
of all lengths >= 2 in the complete graph on 16 spots with those
precedence constraints, by DP over subsets: dp[mask][last] is the
number of passwords using precisely the spots in mask and ending
at last.  A transition to nxt is allowed when all spots strictly
between last and nxt are already in mask.  The same DP on 3x3
gives the stated 389488, which is asserted as a check.

Answer: 4350069824940
"""
from math import gcd


def count_passwords(side):
    n = side * side
    pts = [(i % side, i // side) for i in range(n)]
    between = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            dx, dy = pts[j][0] - pts[i][0], pts[j][1] - pts[i][1]
            g = gcd(dx, dy)
            mask = 0
            for t in range(1, g):
                x, y = pts[i][0] + dx * t // g, pts[i][1] + dy * t // g
                mask |= 1 << (y * side + x)
            between[i][j] = mask
    size = 1 << n
    dp = [[0] * n for _ in range(size)]
    for i in range(n):
        dp[1 << i][i] = 1
    total = 0
    for mask in range(size):
        row = dp[mask]
        if not any(row):
            continue
        if bin(mask).count("1") >= 2:
            total += sum(row)
        not_mask = (~mask) & (size - 1)
        for last in range(n):
            val = row[last]
            if not val:
                continue
            cand = not_mask
            while cand:
                bit = cand & -cand
                nxt = bit.bit_length() - 1
                cand ^= bit
                if between[last][nxt] & ~mask == 0:
                    dp[mask | bit][nxt] += val
    return total


def solve():
    assert count_passwords(3) == 389488
    return count_passwords(4)


if __name__ == "__main__":
    print(solve())
