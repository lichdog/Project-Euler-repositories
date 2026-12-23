"""Problem 914: Largest inradius of a primitive Pythagorean triangle fitting strictly inside a circle of radius 10^18.
Approach: With Euclid parameters p>q, the inradius is q(p-q) and the hypotenuse is p^2+q^2<2R. For each q near the real optimum the best p is the largest feasible one with opposite parity and gcd(p,q)=1; an exact upper-bound inequality for q(p-q) certifies that searching the computed q-interval suffices, expanding the interval if needed.
Answer: 414213562371805310
Link: https://projecteuler.net/problem=914
"""
import math


def _best_in_window(limit, q_lo, q_hi):
    best = 0
    q_hi = min(q_hi, math.isqrt(limit // 2))
    for q in range(max(1, q_lo), q_hi + 1):
        p = math.isqrt(limit - q * q)
        while p > q and ((p - q) % 2 == 0 or math.gcd(p, q) != 1):
            p -= 1
        if p > q:
            val = q * (p - q)
            if val > best:
                best = val
    return best


def solve(radius=10**18):
    limit = 2 * radius - 1  # hypotenuse < 2R, and hypotenuse is odd
    q0 = int(math.sqrt(limit / ((1 + math.sqrt(2)) ** 2 + 1)))
    window = 10000
    while True:
        best = _best_in_window(limit, q0 - window, q0 + window)
        # q can only beat `best` if q*(sqrt(limit-q^2)-q) > best,
        # equivalently q^2*(limit-q^2) > (best+q^2)^2. This holds on a
        # single interval around q0; find it by binary search.
        def can_beat(q):
            return q * q * (limit - q * q) > (best + q * q) ** 2

        lo, hi = 1, q0
        while lo < hi:
            mid = (lo + hi) // 2
            if can_beat(mid):
                hi = mid
            else:
                lo = mid + 1
        left = lo
        lo, hi = q0, math.isqrt(limit // 2)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can_beat(mid):
                lo = mid
            else:
                hi = mid - 1
        right = lo
        if left >= q0 - window and right <= q0 + window:
            return best
        window = max(q0 - left, right - q0) + 10


if __name__ == "__main__":
    print(solve())
