"""Digit-sum division sum.

https://projecteuler.net/problem=776

Approach: digit DP over the decimal digits of N grouping numbers by digit
sum s, accumulating exact count and exact sum of the numbers in each group.
Then F(N) = sum_s (sum of numbers with digit sum s) / s, evaluated with
exact rational arithmetic and printed in scientific notation.

Answer: 9.627509725002e33
"""

from decimal import Decimal, getcontext
from fractions import Fraction


def F(N: int) -> Fraction:
    digits = list(map(int, str(N)))
    max_sum = 9 * len(digits)
    # dp[sum] = (count, total of numbers) for the prefix processed so far,
    # for prefixes already strictly below N; the tight prefix is tracked
    # separately by its digit sum and value.
    dp_count = [0] * (max_sum + 1)
    dp_total = [0] * (max_sum + 1)
    tight_sum = 0
    tight_val = 0
    for d in digits:
        new_count = [0] * (max_sum + 1)
        new_total = [0] * (max_sum + 1)
        for s in range(max_sum + 1):
            c = dp_count[s]
            if c:
                # append any digit 0..9
                base = dp_total[s] * 10
                for nd in range(10):
                    new_count[s + nd] += c
                    new_total[s + nd] += base + c * nd
        # branch off the tight prefix with a smaller digit
        for nd in range(d):
            new_count[tight_sum + nd] += 1
            new_total[tight_sum + nd] += tight_val * 10 + nd
        dp_count, dp_total = new_count, new_total
        tight_sum += d
        tight_val = tight_val * 10 + d
    # include N itself
    dp_count[tight_sum] += 1
    dp_total[tight_sum] += tight_val
    result = Fraction(0)
    for s in range(1, max_sum + 1):
        if dp_total[s]:
            result += Fraction(dp_total[s], s)
    return result


def solve() -> str:
    getcontext().prec = 60
    value = F(1234567890123456789)
    dec = Decimal(value.numerator) / Decimal(value.denominator)
    # format with 12 digits after the decimal point in scientific notation
    exponent = dec.adjusted()
    mantissa = dec.scaleb(-exponent)
    text = f"{mantissa:.12f}e{exponent}"
    print(text)
    return text


if __name__ == "__main__":
    solve()
