"""Problem 591: Sum of |a| for the best approximations a + b*sqrt(d) to pi, d < 100.
https://projecteuler.net/problem=591
Approach: For each non-square d, points a + b*sqrt(d) with |a|, |b| <= 10^13
form a two-dimensional lattice after scaling the error coordinate by
100*B^2 and the b coordinate by 100. Gauss reduction of that lattice (in exact
integer arithmetic) gives a basis in which every point that could beat the
best candidate found lies in a small coefficient box, which is enumerated and
scored with high-precision Decimal arithmetic.
"""
import math
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
PI = Decimal(
    "3.141592653589793238462643383279502884197169399375105820974944592307816406"
    "286208998628034825342117067982148086513282306647"
)


def gauss_reduce(u, v):
    def dot(p, q):
        return p[0] * q[0] + p[1] * q[1]

    while True:
        if dot(v, v) < dot(u, u):
            u, v = v, u
        numerator = dot(u, v)
        denominator = dot(u, u)
        mu = (2 * numerator + denominator) // (2 * denominator) if numerator >= 0 else -(
            (2 * (-numerator) + denominator) // (2 * denominator)
        )
        if mu == 0:
            return u, v
        v = [v[i] - mu * u[i] for i in range(4)]


def best_approximation(d, bound):
    scale = 100 * bound * bound
    weight = 100
    t = int((Decimal(d).sqrt() * scale).to_integral_value(rounding="ROUND_HALF_EVEN"))
    p = int((PI * scale).to_integral_value(rounding="ROUND_HALF_EVEN"))
    # Lattice vectors [x, y, a, b]: a-step and b-step.
    u, v = gauss_reduce([scale, 0, 1, 0], [t, weight, 0, 1])
    det = u[0] * v[1] - u[1] * v[0]
    alpha = Fraction(p * v[1], det)
    beta = Fraction(-u[1] * p, det)
    sqrt_d = Decimal(d).sqrt()

    def evaluate(i, j):
        a = i * u[2] + j * v[2]
        b = i * u[3] + j * v[3]
        if abs(a) > bound or abs(b) > bound:
            return None
        return abs(Decimal(a) + Decimal(b) * sqrt_d - PI), a, b

    candidate = None
    for radius in (3, 10, 30, 100):
        for i in range(math.floor(alpha) - radius, math.floor(alpha) + radius + 1):
            for j in range(math.floor(beta) - radius, math.floor(beta) + radius + 1):
                result = evaluate(i, j)
                if result and (candidate is None or result[0] < candidate[0]):
                    candidate = result
        if candidate is not None:
            break

    # Any feasible point beating the candidate lies within this scaled
    # distance of the target; dual-basis bounds turn that into coefficient
    # ranges around (alpha, beta).
    max_distance = math.hypot(
        float(Decimal(scale) * candidate[0] + bound // 2 + 1), weight * bound
    )
    range_i = int(max_distance * math.hypot(v[0], v[1]) / abs(det)) + 2
    range_j = int(max_distance * math.hypot(u[0], u[1]) / abs(det)) + 2
    for i in range(math.floor(alpha) - range_i, math.floor(alpha) + range_i + 1):
        for j in range(math.floor(beta) - range_j, math.floor(beta) + range_j + 1):
            result = evaluate(i, j)
            if result and result[0] < candidate[0]:
                candidate = result
    return candidate


def solve(bound=10**13):
    total = 0
    for d in range(1, 100):
        if math.isqrt(d) ** 2 == d:
            continue
        total += abs(best_approximation(d, bound)[1])
    return total


if __name__ == "__main__":
    print(solve())
