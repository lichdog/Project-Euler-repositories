"""Problem 258: Find a far term of a lagged Fibonacci sequence modulo 20092010.
Approach: Binary exponentiation of polynomials modulo x^2000-x-1 gives the
coefficients expressing the required term in the initial values, which are
all one, so the answer is the coefficient sum.
Answer: 12747994
"""
import numpy as np

MOD = 20092010
ORDER = 2000


def multiply(a, b):
    c = np.convolve(a, b) % MOD
    for degree in range(len(c) - 1, ORDER - 1, -1):
        coef = c[degree]
        if coef:
            c[degree - ORDER] += coef
            c[degree - ORDER + 1] += coef
    return c[:ORDER] % MOD


def solve():
    result = np.zeros(ORDER, dtype=np.int64)
    result[0] = 1
    base = np.zeros(ORDER, dtype=np.int64)
    base[1] = 1
    exponent = 10 ** 18
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        base = multiply(base, base)
        exponent >>= 1
    return int(result.sum() % MOD)


if __name__ == "__main__":
    print(solve())
