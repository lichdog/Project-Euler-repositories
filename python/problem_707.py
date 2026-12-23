"""Sum of numbers of solvable Lights Out states over Fibonacci heights.

https://projecteuler.net/problem=707

The solvable states of a w x h board are the image of the toggle map,
so their number is 2^(wh - nullity).  Writing x_i for the presses in
row i and A for the tridiagonal matrix I + (left shift) + (right shift)
over GF(2), a homogeneous solution satisfies x_0 = x_{h+1} = 0 and
x_{i+1} = A x_i + x_{i-1}; hence x_{h+1} = P_h(A) x_1 where
P_0 = 1, P_1 = t, P_h = t P_{h-1} + P_{h-2}.  Since A is
nonderogatory, the nullity is the degree of gcd(P_h, chi_A), where
chi_A is the characteristic polynomial of A, given by
Q_0 = 1, Q_1 = t + 1, Q_w = (t + 1) Q_{w-1} + Q_{w-2} over GF(2).
For h running over Fibonacci numbers, the pair (P_h, P_{h-1}) modulo
Q_w is updated with the matrix identity
    P_{a+b}   = P_a P_b + P_{a-1} P_{b-1},
    P_{a+b-1} = P_a P_{b-1} + P_{a-1} P_{b-2},
so each step costs a few polynomial multiplications of degree < w,
represented as bit-packed integers.

Answer: 652907799
"""

MOD = 1_000_000_007


def poly_mod_mul(a, b, modulus_poly):
    """Multiply GF(2) polynomials (as ints) modulo modulus_poly."""
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        b >>= 1
    deg_mod = modulus_poly.bit_length() - 1
    while result.bit_length() - 1 >= deg_mod:
        result ^= modulus_poly << (result.bit_length() - 1 - deg_mod)
    return result


def poly_gcd_degree(a, b):
    while b:
        # Replace a by a mod b.
        while a.bit_length() >= b.bit_length() and a:
            a ^= b << (a.bit_length() - b.bit_length())
        a, b = b, a
    return a.bit_length() - 1


def characteristic(w):
    # Q_0 = 1, Q_1 = t + 1, Q_k = (t + 1) Q_{k-1} + Q_{k-2}.
    if w == 0:
        return 1
    q_prev, q_cur = 1, 0b11
    for _ in range(2, w + 1):
        q_prev, q_cur = q_cur, ((q_cur << 1) ^ q_cur ^ q_prev)
    return q_cur


def nullity(w, h, q_poly, p_h=None):
    """Nullity for a w x h board; p_h may be P_h mod Q_w if known."""
    if p_h is None:
        # Compute P_h mod Q_w by binary exponentiation of [[t,1],[1,0]].
        # Represent the power by (P_k, P_{k-1}); doubling and increment
        # formulas follow from the matrix product.
        def combine(pair_a, pair_b):
            # (P_a, P_{a-1}), (P_b, P_{b-1}) -> (P_{a+b}, P_{a+b-1})
            pa, pa1 = pair_a
            pb, pb1 = pair_b
            pb2 = poly_mod_mul(0b10, pb1, q_poly) ^ pb  # P_{b-2} = t P_{b-1} + P_b
            p_ab = poly_mod_mul(pa, pb, q_poly) ^ poly_mod_mul(pa1, pb1, q_poly)
            p_ab1 = poly_mod_mul(pa, pb1, q_poly) ^ poly_mod_mul(pa1, pb2, q_poly)
            return p_ab, p_ab1

        result = (0b10, 1)  # (P_1, P_0), for the leading bit of h
        # Process remaining bits of h from most significant down.
        for bit in bin(h)[3:]:
            result = combine(result, result)
            if bit == "1":
                result = combine(result, (0b10, 1))
        p_h = result[0] if h >= 1 else 1
    return poly_gcd_degree(p_h, q_poly)


def F(w, h):
    q_poly = characteristic(w)
    return pow(2, w * h - nullity(w, h, q_poly), MOD)


def S(w, n):
    """Sum_{k=1}^n F(w, f_k) modulo MOD, f_1 = f_2 = 1."""
    q_poly = characteristic(w)
    # Pairs (P_{f_k}, P_{f_k - 1}) modulo Q_w, updated by Fibonacci step.
    # f_1 = 1: (P_1, P_0) = (t, 1).  f_2 = 1: same pair.
    pairs = [(0b10, 1), (0b10, 1)]
    fibs = [1, 1]
    total = 0
    for k in range(1, n + 1):
        if k <= 2:
            pair = pairs[k - 1]
            h = fibs[k - 1]
        else:
            # f_k = f_{k-1} + f_{k-2}; combine the two previous pairs.
            pa, pa1 = pairs[-1]
            pb, pb1 = pairs[-2]
            pb2 = poly_mod_mul(0b10, pb1, q_poly) ^ pb
            pair = (
                poly_mod_mul(pa, pb, q_poly) ^ poly_mod_mul(pa1, pb1, q_poly),
                poly_mod_mul(pa, pb1, q_poly) ^ poly_mod_mul(pa1, pb2, q_poly),
            )
            h = fibs[-1] + fibs[-2]
            pairs.append(pair)
            fibs.append(h)
            pairs.pop(0)
            fibs.pop(0)
        null = poly_gcd_degree(pair[0], q_poly)
        total = (total + pow(2, w * h - null, MOD)) % MOD
    return total


def solve():
    assert F(1, 2) == 2
    assert F(3, 3) == 512
    assert F(4, 4) == 4096
    assert F(7, 11) == 270016253
    assert S(3, 3) == 32
    assert S(4, 5) == 1052960
    assert S(5, 7) == 346547294
    return S(199, 199)


if __name__ == "__main__":
    print(solve())
