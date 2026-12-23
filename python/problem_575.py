"""Problem 575: Probability that a wandering robot is in a square-numbered room.
https://projecteuler.net/problem=575
Approach: The two possible stay rules have stationary distributions proportional to degree+1 and to degree respectively; averaging the square-room mass under both gives the answer.
"""
from decimal import Decimal, getcontext
from fractions import Fraction


def solve(size=1000):
    square_degree = 0
    for s in range(1, size + 1):
        room = s * s
        row, col = divmod(room - 1, size)
        degree = (row > 0) + (row < size - 1) + (col > 0) + (col < size - 1)
        square_degree += degree
    total_degree = 4 * size * (size - 1)
    probability = Fraction(1, 2) * (
        Fraction(square_degree + size, total_degree + size * size)
        + Fraction(square_degree, total_degree)
    )
    getcontext().prec = 50
    value = Decimal(probability.numerator) / Decimal(probability.denominator)
    return f"{value:.12f}"


if __name__ == "__main__":
    print(solve())
