"""Problem 281: Sum every value, up to 10^15, of the number of circular arrangements of m toppings each used n times.
Approach: Burnside's lemma over rotations gives a divisor sum involving Euler's totient and multinomial coefficients; simple lower bounds limit the pairs (m, n) that can qualify.
Answer: 1485776387445623
"""
from math import factorial

def _phi(n):
    result, x, p = n, n, 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0:
                x //= p
            result -= result // p
        p += 1 if p == 2 else 2
    if x > 1:
        result -= result // x
    return result

def _f(m, n):
    total = 0
    for d in range(1, n + 1):
        if n % d == 0:
            total += _phi(d) * factorial(m * n // d) // factorial(n // d) ** m
    return total // (m * n)

def solve():
    limit = 10 ** 15
    total = 0
    m = 2
    while factorial(m - 1) <= limit:
        n = 1
        # f(m, n) >= (m!)^n / (mn), so this bounds n for each m.
        while factorial(m) ** n // (m * n) <= limit:
            value = _f(m, n)
            if value <= limit:
                total += value
            n += 1
        m += 1
    return total

if __name__ == "__main__":
    print(solve())
