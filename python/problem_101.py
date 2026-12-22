"""Problem 101: Sum the first incorrect terms of polynomial fits to an alternating degree-ten generating function.
Approach: For each k from 1 to 10, interpolate the first k values exactly with Lagrange fractions and evaluate at k+1.
Answer: 37076114526
"""
from fractions import Fraction


def solve():
    def u(n):
        return sum((-n) ** i for i in range(11))

    total = 0
    for k in range(1, 11):
        x = k + 1
        value = Fraction(0)
        for i in range(1, k + 1):
            term = Fraction(u(i))
            for j in range(1, k + 1):
                if j != i:
                    term *= Fraction(x - j, i - j)
            value += term
        if value != u(x):
            total += value
    return int(total)


if __name__ == "__main__":
    print(solve())
