"""Problem 617: D(10^18), the total number of mirror power sequences.
https://projecteuler.net/problem=617
Approach: Between successive "mirror" steps a sequence is determined by a
seed x: it runs x, x^e, x^(e^2), ... until a term y with y^e > n/2, then
mirrors to n - y^e. A cycle with a single mirror step has seed x and
n = x + x^E with E = e^k, contributing k starting points. Any other valid
sequence feeds into such a cycle, and its seed predecessors are found from
a^E = n - v over cycle points v, with E a power of e and the minimality
condition that the mirror step is the first to exceed n/2. The two large
families (e, k) = (2, 1) and (3, 1) are counted by root extraction, with
predecessors only when x is a perfect square or cube respectively; all
other families are enumerated directly.
"""
import math


def _pow_limit(a, e, limit):
    result = 1
    for _ in range(e):
        result *= a
        if result > limit:
            return result
    return result


def _iroot(value, e):
    a = int(round(value ** (1.0 / e))) if value > 0 else 0
    a = max(a, 1)
    while _pow_limit(a + 1, e, value) <= value:
        a += 1
    while _pow_limit(a, e, value) > value:
        a -= 1
    return a


def _max_x(limit, exponent):
    """Largest x with x + x^exponent <= limit."""
    lo, hi = 0, int(limit ** (1.0 / exponent)) + 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid + _pow_limit(mid, exponent, limit) <= limit:
            lo = mid
        else:
            hi = mid - 1
    return lo


def _preperiod_count(n, e, cycle_points):
    seen = set(cycle_points)
    frontier = list(cycle_points)
    exponents = []
    exponent = e
    while _pow_limit(2, exponent, n) <= n:
        exponents.append(exponent)
        if exponent > 60 // e:
            break
        exponent *= e
    count = 0
    while frontier:
        v = frontier.pop()
        value = n - v
        for exponent in exponents:
            if _pow_limit(2, exponent, value) > value:
                continue
            a = _iroot(value, exponent)
            if a < 2 or _pow_limit(a, exponent, value) != value:
                continue
            if exponent > e and _pow_limit(a, exponent // e, n // 2) > n // 2:
                continue
            if a in seen:
                continue
            seen.add(a)
            frontier.append(a)
            count += 1
    return count


def total_sequences(limit):
    total = 0
    e = 2
    while _pow_limit(2, e, limit) <= limit:
        exponent, k = e, 1
        while _pow_limit(2, exponent, limit) <= limit:
            x_max = _max_x(limit, exponent)
            if x_max >= 2:
                total += k * (x_max - 1)
                if (e, k) == (2, 1):
                    # Predecessors require a^E = x^2, so x must be a square.
                    a = 2
                    while a * a <= x_max:
                        x = a * a
                        total += _preperiod_count(x + x * x, e, [x])
                        a += 1
                elif (e, k) == (3, 1):
                    # Predecessors require a^E = x^3, so x must be a cube.
                    a = 2
                    while a**3 <= x_max:
                        x = a**3
                        total += _preperiod_count(x + x**3, e, [x])
                        a += 1
                else:
                    for x in range(2, x_max + 1):
                        n = x + x**exponent
                        cycle = [x ** (e**j) for j in range(k)]
                        total += _preperiod_count(n, e, cycle)
            if exponent > 60 // e:
                break
            exponent *= e
            k += 1
        e += 1
    return total


def solve():
    return total_sequences(10**18)


if __name__ == "__main__":
    print(solve())
