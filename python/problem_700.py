"""Problem 700: Eulercoin.
https://projecteuler.net/problem=700
Approach: The values are C*n mod M. A record low at step n means C*n - M*p
is a new minimum positive value, i.e. p/n is a best one-sided rational
approximation to C/M from below. All such approximations are semiconvergents
of the continued fraction of C/M, so enumerating every intermediate fraction,
sorting by denominator and keeping decreasing values C*q - M*p (plus the
initial record n = 1) gives every Eulercoin; their sum is the answer.
"""

C = 1504170715041707
M = 4503599627370517


def records():
    # Continued fraction of C/M.
    terms = []
    a, b = C, M
    while b:
        terms.append(a // b)
        a, b = b, a % b
    # Semiconvergents p/q.
    fractions = {(1, 0)}  # initial record n = 1
    p_prev2, p_prev1 = 0, 1
    q_prev2, q_prev1 = 1, 0
    for term in terms:
        for k in range(1, term + 1):
            fractions.add((k * q_prev1 + q_prev2, k * p_prev1 + p_prev2))
        p_prev2, p_prev1 = p_prev1, term * p_prev1 + p_prev2
        q_prev2, q_prev1 = q_prev1, term * q_prev1 + q_prev2
    best = None
    result = []
    for q, p in sorted(fractions):
        if q == 0:
            continue
        value = C * q - M * p
        if value > 0 and (best is None or value < best):
            best = value
            result.append((q, value))
    return result


def solve():
    return sum(value for _, value in records())


if __name__ == "__main__":
    print(solve())
