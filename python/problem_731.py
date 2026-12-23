"""
Project Euler 731: A Stoneham Number
https://projecteuler.net/problem=731

Find ten decimal digits, starting at position 10^16, of the sum over i
of 1 / (3^i * 10^(3^i)).

Approach: only terms with 3^i below the digit position can matter.
For each such term, floor(10^E / 3^i) modulo 10^10 is obtained from
10^E modulo 3^i * 10^10 by integer division; the fractional parts of
the terms are summed exactly as fractions to get the carry into the
last retained digit.  Later terms are far below one unit in the
tenth retained place.

Answer: 6086371427
"""

from fractions import Fraction

MOD = 10 ** 10


def digits_from(n: int) -> str:
    """Ten digits starting at the n-th decimal digit (1-indexed)."""
    exponent = n + 9  # we want floor(10^(n+9) * A) mod 10^10
    total = 0
    carry = Fraction(0)
    i = 1
    while 3 ** i <= exponent:
        d = 3 ** i
        e = exponent - d
        rem = pow(10, e, d * MOD)
        total += rem // d
        carry += Fraction(pow(10, e, d), d)
        i += 1
    total += carry.numerator // carry.denominator
    return f"{total % MOD:010d}"


def solve() -> str:
    assert digits_from(100) == "4938271604"
    assert digits_from(10 ** 8) == "2584642393"
    answer = digits_from(10 ** 16)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
