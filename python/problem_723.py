"""Sum over divisors of counts of Pythagorean lattice quadrilaterals.

https://projecteuler.net/problem=723

For vertices P1..P4 in circular order on x^2 + y^2 = d, the side
condition is (P1 + P3) . (P2 + P4) = 0.  Write the opposite pairs as
A = {z, w} and B = {z', w'} in Gaussian integers.  Since
conj(z + w) = d (1/z + 1/w), perpendicularity of the pair sums is
equivalent to: A antipodal, or B antipodal, or zw + z'w' = 0.

Count interleaving pair-of-pairs {A, B} by cases.  If at least one
pair is a diameter: with M = (number of lattice points)/2 diameters,
a fixed diameter is interleaved by (M-1)^2 choices of B (one endpoint
on each side), and configurations with two diameters are counted
twice, giving M (M-1)^2 - C(M, 2).

Otherwise zw + z'w' = 0 and neither pair is antipodal.  Flipping one
chosen endpoint of A and one of B to their antipodes preserves the
product condition, never creates an antipodal pair or a shared
endpoint (either would contradict zw + z'w' = 0), and replaces the
half-separations alpha, beta of the pairs by 90-alpha, 90-beta; since
the pairs interleave exactly when alpha + beta > 90 degrees, this
involution shows half of the non-antipodal product configurations
interleave.  So it remains to count all disjoint product
configurations and those with an antipodal pair.

For d with prime factorisation prod p_i^(e_i) (all p_i = 1 mod 4),
lattice points correspond to exponent choices a_i in [0, e_i] and a
unit.  Put P = prod (e_i + 1) (so there are 4P points),
T(e) = sum_s (e+1-|s-e|)^2 and E(e) = sum_a (e+1-|e-2a|).
Grouping pairs by their product zw (exponent sums s_i and unit)
gives, after removing configurations sharing an endpoint,
    #product configurations = 8 prod T(e_i) - 4 prod E(e_i) - 8P^2 + 5P,
while antipodal product configurations number 4 prod E(e_i) - 3P
(two perpendicular diameters, or one diameter with the other pair
having product equal to the square of a diameter endpoint).
Combining the cases,
    f(sqrt(d)) = 8P^3 - 14P^2 + 7P + 4 prod T(e_i) - 4 prod E(e_i).
Summing over divisors d of n factorises over the primes of n, since
every term is a product over i of a function of e_i(d).

Answer: 1395793419248
"""

# Exponents in n = 5^6 * 13^3 * 17^2 * 29 * 37 * 41 * 53 * 61.
EXPONENTS = [6, 3, 2, 1, 1, 1, 1, 1]


def T(e):
    return sum((e + 1 - abs(s - e)) ** 2 for s in range(2 * e + 1))


def E(e):
    return sum(e + 1 - abs(e - 2 * a) for a in range(e + 1))


def f_from_exponents(exps):
    P = 1
    prod_T = 1
    prod_E = 1
    for e in exps:
        P *= e + 1
        prod_T *= T(e)
        prod_E *= E(e)
    return 8 * P**3 - 14 * P**2 + 7 * P + 4 * prod_T - 4 * prod_E


def S_from_exponents(exps):
    """Sum of f(sqrt(d)) over d whose prime exponents are <= exps."""
    # Each term of f factorises over primes.
    sum_P = sum_P2 = sum_P3 = sum_T = sum_E = 1
    for max_e in exps:
        sum_P *= sum(e + 1 for e in range(max_e + 1))
        sum_P2 *= sum((e + 1) ** 2 for e in range(max_e + 1))
        sum_P3 *= sum((e + 1) ** 3 for e in range(max_e + 1))
        sum_T *= sum(T(e) for e in range(max_e + 1))
        sum_E *= sum(E(e) for e in range(max_e + 1))
    return 8 * sum_P3 - 14 * sum_P2 + 7 * sum_P + 4 * sum_T - 4 * sum_E


def solve():
    assert f_from_exponents([]) == 1        # f(1)
    assert f_from_exponents([1]) == 38      # f(sqrt(5))
    assert f_from_exponents([2]) == 167     # f(5)
    assert S_from_exponents([2, 1]) == 2370     # S(325)
    assert S_from_exponents([1, 1, 1]) == 5535  # S(1105)
    return S_from_exponents(EXPONENTS)


if __name__ == "__main__":
    print(solve())
