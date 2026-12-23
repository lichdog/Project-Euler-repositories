"""Sum over all row/column orientations of the number of strongly connected components of a grid graph.

https://projecteuler.net/problem=716

Each row of horizontal edges points one way and each column of vertical
edges points one way.  There is at most one non-trivial strongly
connected component.  A cell (i, j) lies in it exactly when one of the
two cyclic patterns holds:
  clockwise:        a rightward row at or above i, a leftward row at or
                    below i, an upward column at or left of j, and a
                    downward column at or right of j;
  counterclockwise: the same with all directions reversed.
Counting row orientations satisfying the clockwise condition at row i
gives 2^H - 2^(H-i-1) - 2^i (exclude those with no rightward row in
the top part or no leftward row in the bottom part), and similarly for
columns; orientations satisfying both patterns at row i number
2 (2^i - 1) (2^(H-i-1) - 1).  Inclusion-exclusion over the two patterns
and summing over cells (the sums factorise) gives the total size of
the non-trivial components over all orientations.  A non-trivial
component exists exactly when the row orientations contain a
right-over-left transition and the columns an up-left-of-down
transition, or vice versa; counting orientation types (none, one
transition type only, both) gives how often that happens.  The answer
is HW * 2^(H+W) minus (total component size - number of orientations
with a non-trivial component).

Answer: 238948623
"""

MOD = 1_000_000_007


def C(H, W):
    # Sums over i of the row counts above, and similarly over j.
    # sum_i (2^H - 2^(H-i-1) - 2^i) = (H-2) 2^H + 2
    # sum_i 2 (2^i - 1)(2^(H-i-1) - 1) = (H-4) 2^H + 2H + 4
    pow_h = pow(2, H, MOD)
    pow_w = pow(2, W, MOD)
    sum_r1 = ((H - 2) * pow_h + 2) % MOD
    sum_c1 = ((W - 2) * pow_w + 2) % MOD
    sum_rboth = ((H - 4) * pow_h + 2 * H + 4) % MOD
    sum_cboth = ((W - 4) * pow_w + 2 * W + 4) % MOD
    total_size = (2 * sum_r1 * sum_c1 - sum_rboth * sum_cboth) % MOD

    # Orientations with no directed cycle, by row type:
    #   constant rows: 2 * 2^W
    #   one transition type only: 2 (H-1) (W+1)
    #   both transition types: (2^H - 2H) * 2
    total_orientations = pow(2, H + W, MOD)
    no_cycle = (
        2 * pow_w + 2 * (H - 1) * (W + 1) + 2 * (pow_h - 2 * H)
    ) % MOD
    with_cycle = (total_orientations - no_cycle) % MOD

    return (H * W % MOD * total_orientations - (total_size - with_cycle)) % MOD


def solve():
    assert C(3, 3) == 408
    assert C(3, 6) == 4696
    assert C(10, 20) == 988971143
    return C(10000, 20000)


if __name__ == "__main__":
    print(solve())
