"""Problem 624: Q(P(10^18), 1000000009), where P(n) is the probability
that the waiting time for two consecutive heads is divisible by n.
https://projecteuler.net/problem=624
Approach: The waiting time M satisfies Prob(M=m) = F_{m-1}/2^m with F the
Fibonacci numbers. Binet's formula turns P(n) = sum_k Prob(M=kn) into two
geometric series in ((1+sqrt5)/4)^n and ((1-sqrt5)/4)^n, evaluated in the
quadratic extension of the field modulo the given prime; the sqrt5 part
cancels, leaving P(n) modulo the prime.
"""


def _mul(x, y, p):
    a, b = x
    c, d = y
    return ((a * c + 5 * b * d) % p, (a * d + b * c) % p)


def _pow(x, e, p):
    result = (1, 0)
    while e:
        if e & 1:
            result = _mul(result, x, p)
        x = _mul(x, x, p)
        e >>= 1
    return result


def _inv(x, p):
    a, b = x
    norm = (a * a - 5 * b * b) % p
    inv_norm = pow(norm, -1, p)
    return (a * inv_norm % p, -b * inv_norm % p)


def probability_mod(n, p):
    """P(n) as an element of the field modulo prime p."""
    inv4 = pow(4, -1, p)
    phi_half = (inv4, inv4)  # (1+sqrt5)/4
    psi_half = (inv4, -inv4 % p)  # (1-sqrt5)/4
    a_pow = _pow(phi_half, n, p)
    b_pow = _pow(psi_half, n, p)
    # -psi * A/(1-A) + phi * B/(1-B), with phi, psi = (1 +- sqrt5)/2
    inv2 = pow(2, -1, p)
    phi = (inv2, inv2)
    psi = (inv2, -inv2 % p)
    term_a = _mul(psi, _mul(a_pow, _inv((1 - a_pow[0], -a_pow[1]), p), p), p)
    term_b = _mul(phi, _mul(b_pow, _inv((1 - b_pow[0], -b_pow[1]), p), p), p)
    total = ((term_b[0] - term_a[0]) % p, (term_b[1] - term_a[1]) % p)
    # Divide by sqrt5: (a + b sqrt5)/sqrt5 = b + (a/5) sqrt5.
    value, sqrt_part = total[1], total[0] * pow(5, -1, p) % p
    assert sqrt_part == 0
    return value


def q_value(n, p):
    value = probability_mod(n, p)
    return value if value != 0 else p


def solve():
    return q_value(10**18, 1_000_000_009)


if __name__ == "__main__":
    print(solve())
