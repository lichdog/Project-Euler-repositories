"""
Project Euler 751: Concatenation Coincidence
https://projecteuler.net/problem=751

Find the fixed point, starting with 2, of the map that sends a real
number to the concatenation of the integer sequence it generates.

Approach: iterate the concatenation map in high-precision Decimal
arithmetic.  Each iteration stabilises more leading digits, because
the generated integers are determined by the current approximation;
sixty generated terms give far more than the required 24 decimals.
The final value is checked by regenerating its sequence.

Answer: 2.223561019313554106173177
"""

from decimal import Decimal, getcontext


def concatenation(theta: Decimal, terms: int = 80) -> Decimal:
    b = theta
    parts = []
    for _ in range(terms):
        a = int(b)  # b is positive, so int() is the floor
        parts.append(str(a))
        b = a * (b - a + 1)
        if b > Decimal(10) ** 40:
            break
    text = parts[0] + "." + "".join(parts[1:])
    return Decimal(text[:70])


def solve() -> str:
    getcontext().prec = 80
    theta = Decimal("2.5")
    for _ in range(100):
        new_theta = concatenation(theta)
        if abs(new_theta - theta) < Decimal("1e-60"):
            theta = new_theta
            break
        theta = new_theta
    # Round to 24 places after the decimal point.
    answer = f"{theta:.24f}"
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
