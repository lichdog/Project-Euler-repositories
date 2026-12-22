"""Problem 33: Find the denominator, in lowest terms, of the product of the four curious digit-cancelling fractions.
Approach: Enumerate two-digit fractions below 1, cancel a shared non-zero digit, and check equality by cross-multiplication.
Answer: 100
"""
from fractions import Fraction

def solve():
    product = Fraction(1, 1)
    for num in range(10, 100):
        for den in range(num + 1, 100):
            if num % 10 == 0 and den % 10 == 0:
                continue
            n_digits, d_digits = str(num), str(den)
            for d in set(n_digits) & set(d_digits):
                if d == "0":
                    continue
                n2 = int(n_digits.replace(d, "", 1))
                d2 = int(d_digits.replace(d, "", 1))
                if d2 and num * d2 == den * n2:
                    product *= Fraction(num, den)
                    break
    return product.denominator

if __name__ == "__main__":
    print(solve())
