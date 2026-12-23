"""Problem 600: Distinct integer-sided equiangular hexagons with perimeter at most 55106.
https://projecteuler.net/problem=600
Approach: Side lengths a..f around the hexagon close up exactly when
a+b = d+e and b+c = e+f. Counting congruence classes is Burnside's lemma for
the dihedral group acting on side-length sequences: the identity count is a
sum over the offset u = d-a, and each rotation/reflection type reduces to
elementary counts of positive solutions of one linear equation.
"""
from math import comb


def identity_count(limit):
    total = 0
    for u in range(-limit, limit + 1):
        # d = a+u, e = b-u, f = c+u; perimeter = 2(a+b+c)+u.
        low_a = max(1, 1 - u)
        low_b = max(1, 1 + u)
        excess = (limit - u) // 2 - (2 * low_a + low_b)
        if excess >= 0:
            total += comb(excess + 3, 3)
    return total


def reflection_side_count(limit):
    # Sequences a,b,c,d,c,b with a+b = d+c; put p = b+c, r = |c-b|.
    total = 0
    for p in range(2, limit // 2 + 1):
        k = limit // 2 - p
        if k <= 0:
            continue
        r_max = min(p - 2, 2 * k - 1)
        if p % 2 == 0:
            # r = 2t; one (b,c) for t=0, two for t>=1; a,d choices: k-t.
            t_max = r_max // 2
            if t_max >= 0:
                total += k + 2 * (t_max * k - t_max * (t_max + 1) // 2)
        else:
            # r = 2t+1; two (b,c) each; a,d choices: k-t-1.
            t_max = (r_max - 1) // 2
            if t_max >= 0:
                total += 2 * ((t_max + 1) * k - (t_max + 1) * (t_max + 2) // 2)
    return total


def hexagons(limit):
    identity = identity_count(limit)
    rot60 = limit // 6                       # all sides equal (60 and 300 degrees)
    rot120 = comb(limit // 3, 2)             # pattern a,b,a,b,a,b (120 and 240)
    rot180 = comb(limit // 2, 3)             # pattern a,b,c,a,b,c
    refl_side = reflection_side_count(limit)
    # Pattern a,b,a,a,b,a with 4a+2b <= limit.
    refl_vertex = sum((limit - 4 * a) // 2 for a in range(1, limit // 4 + 1))
    total = (
        identity
        + 2 * rot60
        + 2 * rot120
        + rot180
        + 3 * refl_side
        + 3 * refl_vertex
    )
    assert total % 12 == 0
    return total // 12


def solve():
    return hexagons(55106)


if __name__ == "__main__":
    print(solve())
