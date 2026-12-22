"""Problem 104: Find the first Fibonacci number whose first and last nine digits are each pandigital.
Approach: Iterate the tail modulo 10^9, filter candidates by the logarithmic leading digits, and verify survivors exactly by fast doubling.
Answer: 329468
"""
import math
import sys

sys.set_int_max_str_digits(100000)


def fib(n):
    def pair(k):
        if k == 0:
            return 0, 1
        a, b = pair(k // 2)
        c = a * (2 * b - a)
        d = a * a + b * b
        return (d, c + d) if k % 2 else (c, d)

    return pair(n)[0]


def pandigital(text):
    return "0" not in text and len(set(text)) == 9


def solve():
    a, b, n = 1, 1, 2
    log_phi = math.log10((1 + math.sqrt(5)) / 2)
    log_sqrt5 = math.log10(math.sqrt(5))
    while True:
        a, b = b, (a + b) % 10 ** 9
        n += 1
        if not pandigital(f"{b:09d}"):
            continue
        # Binet's formula gives the leading digits to within a unit or two;
        # only candidates near a pandigital value need the exact check.
        lead = int(10 ** (((n * log_phi - log_sqrt5) % 1) + 8))
        if any(pandigital(str(lead + d)) for d in (-2, -1, 0, 1, 2)):
            if pandigital(str(fib(n))[:9]):
                return n


if __name__ == "__main__":
    print(solve())
