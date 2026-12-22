"""Value of n <= 1,000,000 maximising n / phi(n).

Approach: n/phi(n) is the product of p/(p-1) over distinct prime factors,
so it grows by including small primes; the optimum is the largest primorial
not exceeding the limit.
Answer: 510510
"""


def solve():
    n = 1
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n * p > 1_000_000:
            break
        n *= p
    return n


if __name__ == "__main__":
    print(solve())
