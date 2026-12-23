"""Paths to Equality.

From (45,90), steps r:(x,y)->(x+1,2y) and s:(x,y)->(2x,y+1); find the
final value of the unique shortest path of odd length (counting points)
that reaches a point with equal coordinates.

Approach: with R r-steps and S s-steps, writing alpha_b for the number of
r-steps taken when b s-steps have already occurred gives closed forms for
the final coordinates.  Equality forces R=S for any path shorter than the
one found (the cases R-S>=2 and R-S<=-2 need far more steps), and then
R>=46.  For R=46,47,48 the equation
    sum_b alpha_b 2^-b - sum_{b<R} 2^-c_b = 45,   c_b = alpha_0+...+alpha_b
forces alpha_0 close to R, so only a few r-steps occur after the first
s-step; enumerating their positions with pruning finds no solution for
R=46,47 and exactly one for R=48: 45 r-steps, then s-steps with single
r-steps after 40, 42 and 44 s-steps.  Simulating it verifies equality.

Answer: 25332747903959376
https://projecteuler.net/problem=736
"""


def find_path():
    solutions = []
    for R in range(46, 49):
        for alpha0 in range(R + 1):
            rem = R - alpha0
            if rem > 6:
                continue
            base = (45 - alpha0) * (1 << R)
            if base < 0:
                continue
            # Sum of remaining 2^(R-p_i) must equal base + B where
            # B = sum_{b<R} 2^(R-c_b) lies between R and R*2^(R-alpha0).
            lo = base + R
            hi = base + R * (1 << (R - alpha0))
            pos = []

            def rec(start, left, s):
                if left == 0:
                    if lo <= s <= hi:
                        alpha = [0] * (R + 1)
                        alpha[0] = alpha0
                        for p in pos:
                            alpha[p] += 1
                        c = 0
                        B = 0
                        for b in range(R):
                            c += alpha[b]
                            B += 1 << (R - c)
                        if s == base + B:
                            solutions.append((R, alpha[:]))
                    return
                for p in range(start, R + 1):
                    ns = s + (1 << (R - p))
                    if ns > hi:
                        continue
                    if ns + (left - 1) * (1 << (R - p)) < lo:
                        break
                    pos.append(p)
                    rec(p, left - 1, ns)
                    pos.pop()

            rec(1, rem, 0)
        if solutions:
            break
    assert len(solutions) == 1
    R, alpha = solutions[0]
    x, y = 45, 90
    for b in range(R):
        for _ in range(alpha[b]):
            x, y = x + 1, 2 * y
        x, y = 2 * x, y + 1
    for _ in range(alpha[R]):
        x, y = x + 1, 2 * y
    assert x == y
    return x


def solve():
    ans = find_path()
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
