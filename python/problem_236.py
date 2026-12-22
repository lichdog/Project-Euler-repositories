"""Problem 236: Find the largest possible spoilage-rate factor m in a Simpson's paradox setup with five products and two suppliers.
Approach: Write m=p/q in lowest terms. For each product the spoiled counts must be multiples of steps determined by p and q, which bounds p and q into a few cases based on whether 41 divides p and 59 divides q. The three products sharing the same supply ratio aggregate into one variable, turning the overall-rate condition into a bounded linear equation checked for every candidate.
Answer: 123/59
"""
import math
from fractions import Fraction

def _steps(p, q):
    # Denominators arising from the supply ratios 5/41, 59/41 and 59/90.
    d_caviar = (5 if q % 5 == 0 else 1) * (41 if p % 41 == 0 else 1)
    d_group = (59 if q % 59 == 0 else 1) * (41 if p % 41 == 0 else 1)
    d_port = (59 if q % 59 == 0 else 1) * math.gcd(p, 90)
    return d_caviar, d_group, d_port

def _candidates():
    # The Christmas cake step condition gives p, q <= 32*d_group, and the
    # caviar condition gives p, q <= 128*d_caviar <= 26240. Split on
    # whether 41 divides p and whether 59 divides q.
    pairs = []
    for q in range(1, 33):
        for p in range(q + 1, 33):
            pairs.append((p, q))
    for multiple in range(1, 33):
        p = 41 * multiple
        for q in range(1, min(p, 1313)):
            if q % 59:
                pairs.append((p, q))
    for multiple in range(1, 33):
        q = 59 * multiple
        for p in range(q + 1, 1889):
            if p % 41:
                pairs.append((p, q))
    for q_multiple in range(1, 445):
        q = 59 * q_multiple
        for p_multiple in range(1, 641):
            p = 41 * p_multiple
            if p > q:
                pairs.append((p, q))
    for p, q in pairs:
        if math.gcd(p, q) != 1:
            continue
        # Overall versus per-product rates force m^2 < 10086/1475.
        if 1475 * p * p >= 10086 * q * q:
            continue
        d_caviar, d_group, d_port = _steps(p, q)
        if (p <= 128 * d_caviar and q <= 128 * d_caviar
                and p <= 32 * d_group and q <= 32 * d_group
                and p <= 64 * d_port and q <= 64 * d_port):
            yield p, q

def _feasible(p, q):
    d_caviar, d_group, d_port = _steps(p, q)
    # Spoiled counts are step multiples t_caviar, t_group (aggregated over
    # the three ratio-59/41 products) and t_port. Substituting into the
    # overall-rate condition gives a*t_caviar + c*t_port = b*t_group.
    a = (10086 * q * q - 1475 * p * p) // d_caviar
    b = (17405 * p * p - 10086 * q * q) // d_group
    c = (22140 * q * q - 17405 * p * p) // d_port
    caviar_max = 128 * d_caviar // p
    group_max = (32 * d_group // p + 64 * d_group // p
                 + 96 * d_group // p)
    port_max = 64 * d_port // p
    for t_caviar in range(1, caviar_max + 1):
        base = a * t_caviar
        for t_port in range(1, port_max + 1):
            value = base + c * t_port
            if value > 0 and value % b == 0 and 3 <= value // b <= group_max:
                return True
    return False

def solve():
    best = max(Fraction(p, q) for p, q in _candidates() if _feasible(p, q))
    return f"{best.numerator}/{best.denominator}"

if __name__ == "__main__":
    print(solve())
