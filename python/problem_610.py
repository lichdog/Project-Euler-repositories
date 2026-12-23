"""Problem 610: Expected value of the Roman numeral built by a random
symbol generator that skips letters which would break minimal form.
https://projecteuler.net/problem=610
Approach: Skipped letters merely repeat the trial, so at any written
prefix with a appendable letters the stop probability is proportional to
2 and each appendable letter to 14. The sub-1000 part is a finite trie of
minimal numerals, evaluated exactly with fractions from the longest
prefixes backwards. The leading M's form a geometric stage: each step
stops with weight 2, appends another M with weight 14, or exits into the
trie with weight 14 per letter.
"""
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 40

_ONES = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
_TENS = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
_HUNDREDS = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]


def roman(n):
    return _HUNDREDS[n // 100] + _TENS[(n // 10) % 10] + _ONES[n % 10]


def expected_value():
    # Trie nodes: every prefix of a minimal numeral below 1000 is itself a
    # minimal numeral, with the value recorded here.
    value = {}
    children = {}
    for n in range(1, 1000):
        s = roman(n)
        for i in range(1, len(s) + 1):
            prefix = s[:i]
            if prefix not in value:
                # Value of the prefix as a numeral in its own right.
                value[prefix] = None
                children[prefix] = set()
            if i < len(s):
                children[prefix].add(s[i])
    numeral_value = {roman(n): n for n in range(1, 1000)}
    for prefix in value:
        value[prefix] = numeral_value[prefix]

    expectation = {}
    for prefix in sorted(value, key=len, reverse=True):
        kids = children[prefix]
        total = value[prefix] + 7 * sum(
            expectation[prefix + letter] for letter in kids
        )
        expectation[prefix] = Fraction(total, 1 + 7 * len(kids))

    # M-stage: E = (14*(1000 + E) + 14*sum of trie entries) / 100.
    entry_sum = sum(expectation[letter] for letter in "IVXLCD")
    return Fraction(7000 + 7 * entry_sum, 43)


def solve():
    result = expected_value()
    decimal = Decimal(result.numerator) / Decimal(result.denominator)
    return f"{decimal:.8f}"


if __name__ == "__main__":
    print(solve())
