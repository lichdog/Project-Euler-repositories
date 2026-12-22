"""Problem 462: Number of orderings of the 3-smooth numbers up to 10^18 in which every number follows all of its proper divisors, in scientific notation.
https://projecteuler.net/problem=462
Approach: Writing each 3-smooth number as 2^i 3^j turns divisibility into the product order on a Ferrers diagram whose row lengths are floor(log2(N/3^j))+1.  Valid orderings are standard Young tableaux of that shape, counted exactly by the hook-length formula.
Answer: {ans}
"""
import math

def _count(n):
    rows = []
    power3 = 1
    while power3 <= n:
        rows.append((n // power3).bit_length())  # floor(log2(n/3^j)) + 1
        if power3 > n // 3:
            break
        power3 *= 3
    total = sum(rows)
    result = math.factorial(total)
    # Column heights.
    max_row = rows[0]
    heights = [0] * max_row
    for length in rows:
        for i in range(length):
            heights[i] += 1
    for j, length in enumerate(rows):
        for i in range(length):
            hook = (length - i - 1) + (heights[i] - j - 1) + 1
            result //= hook
    return result

def _scientific(value):
    digits = str(value)
    exponent = len(digits) - 1
    mantissa_digits = digits[:11]
    if len(digits) > 11 and digits[11] >= "5":
        mantissa_digits = str(int(mantissa_digits) + 1)
        if len(mantissa_digits) > 11:
            mantissa_digits = mantissa_digits[:11]
            exponent += 1
    mantissa_digits = mantissa_digits.ljust(11, "0")
    return f"{mantissa_digits[0]}.{mantissa_digits[1:]}e{exponent}"

def solve(n=10 ** 18):
    return _scientific(_count(n))

if __name__ == "__main__":
    print(solve())
