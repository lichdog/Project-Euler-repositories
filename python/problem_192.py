"""Problem 192: Sum the denominators of the best approximations to sqrt(n) for non-square n up to 100000, with denominator at most 10^12.
Approach: Generate continued-fraction convergents of sqrt(n) until the denominator would exceed the bound; the best approximation is that convergent or the largest semiconvergent within the bound, and the two are compared exactly by squaring against their midpoint.
Answer: 57060635927998347
"""
import math

def best_denominator(n, limit):
    a0 = math.isqrt(n)
    p_prev, p_cur = 1, a0
    q_prev, q_cur = 0, 1
    m, d, a = 0, 1, a0
    while True:
        m = d * a - m
        d = (n - m * m) // d
        a = (a0 + m) // d
        if a * q_cur + q_prev > limit:
            k = (limit - q_prev) // q_cur
            if k == 0:
                return q_cur
            p2 = k * p_cur + p_prev
            q2 = k * q_cur + q_prev
            # sqrt(n) lies between the two candidates; compare it with their midpoint
            lhs = 4 * n * (q_cur * q2) ** 2
            rhs = (p_cur * q2 + p2 * q_cur) ** 2
            convergent_below = p_cur * p_cur < n * q_cur * q_cur
            semiconvergent_closer = lhs > rhs if convergent_below else lhs < rhs
            return q2 if semiconvergent_closer else q_cur
        p_prev, p_cur = p_cur, a * p_cur + p_prev
        q_prev, q_cur = q_cur, a * q_cur + q_prev

def solve():
    return sum(
        best_denominator(n, 10 ** 12)
        for n in range(1, 100001)
        if math.isqrt(n) ** 2 != n
    )
if __name__ == "__main__":
    print(solve())
