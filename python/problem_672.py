"""Problem 672: One more one, summed up to (7^K - 1)/11 for K = 10^9.
https://projecteuler.net/problem=672
Approach: The process replaces x by ceil(x/7) at a cost of (-x mod 7), so
g(n) is a sum over iterates ceil(n/7^j).  Swapping the order of summation
and writing N = (7^K - 1)/11 reduces H(K), for K a multiple of 10, to a
main term plus a sum over t = 1..K-1 whose coefficients are periodic with
period 10 (through 7^t modulo 11 and floor(7^t/11) modulo 7).  The periodic
geometric sums are evaluated in closed form modulo 1,117,117,717.
"""
from fractions import Fraction

MOD = 1_117_117_717


def _prefix_f(x):
    """Sum_{m=1}^{x} (-m mod 7), as an exact Fraction-free integer formula."""
    return 3 * x + (x % 7) * (7 - x % 7) // 2


def _coefficient(t):
    """A_t and f(floor(7^t/11)+1) in the expansion in the docstring."""
    r = pow(7, t, 11)
    q_mod_7 = (pow(7, t, 77) - r) // 11 % 7  # floor(7^t/11) mod 7, t >= 1
    correction = q_mod_7 * (7 - q_mod_7) // 2
    f_next = (-(q_mod_7 + 1)) % 7
    a_t = Fraction(-3 * r, 11) + correction - 6 + Fraction(r * f_next, 11)
    return a_t, f_next


def _geometric_sum(ratio, terms):
    """1 + ratio + ... + ratio^(terms-1) modulo MOD."""
    if terms == 0:
        return 0
    return (pow(ratio, terms, MOD) - 1) * pow(ratio - 1, -1, MOD) % MOD


def h_value(k):
    """H(k) modulo MOD, for k a multiple of 10."""
    # Main term: (3*(k-1)*7^k - 3)/11 - 1 (the t = 1 term is zero).
    total = (3 * ((k - 1) % MOD) % MOD * pow(7, k, MOD) - 3) * pow(11, -1, MOD) - 1
    # Sum_{t=2}^{k-1} 7^(k-t) A_t, grouped by t modulo 10.
    coeffs = {t: _coefficient(t) for t in range(1, 11)}
    for residue in range(1, 11):
        # t = residue, residue+10, ... below k; exponent s = k-t.
        first_t = residue if residue >= 2 else residue + 10
        if first_t >= k:
            continue
        count = (k - 1 - first_t) // 10 + 1
        # s values are k-first_t, k-first_t-10, ...: geometric in 7^-10.
        a_t = coeffs[residue][0]
        a_mod = a_t.numerator * pow(a_t.denominator, -1, MOD) % MOD
        series = pow(7, k - first_t, MOD) * _geometric_sum(pow(7, -10, MOD), count)
        total += a_mod * series
    # Subtract (1/11) sum_{t=2}^{k-1} f(floor(7^t/11)+1), periodic in t.
    f_sum = 0
    for residue in range(1, 11):
        first_t = residue if residue >= 2 else residue + 10
        if first_t >= k:
            continue
        count = (k - 1 - first_t) // 10 + 1
        f_sum += count * coeffs[residue][1]
    total -= f_sum % MOD * pow(11, -1, MOD)
    return total % MOD


def solve():
    return h_value(10**9)


if __name__ == "__main__":
    print(solve())
