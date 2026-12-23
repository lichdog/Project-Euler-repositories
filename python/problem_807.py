"""Project Euler 807: probability that two random rope loops separate.
https://projecteuler.net/problem=807

Approach: track the relative angular offset r in [0, 1] of the two loops
and an integer linking count s.  One step moves r to t with density
1 - |r - t| keeping s, (r - t)+ raising s by one, and (t - r)+ lowering
it.  The densities stay polynomial; the three integral operators act on
monomials in closed form, so the DP over s is exact polynomial arithmetic
in 50-digit Decimal.  After n - 1 steps the answer is the integral of
the s = 0 density.

Answer: 0.1091523673
"""
from decimal import Decimal, getcontext


def solve(n=80):
    getcontext().prec = 50
    zero = Decimal(0)

    def op_l(p):
        return [zero, zero] + [c / ((k + 1) * (k + 2)) for k, c in enumerate(p)]

    def sums(p):
        a = sum(c / (k + 2) for k, c in enumerate(p))
        b = sum(c / (k + 1) for k, c in enumerate(p))
        return a, b

    def op_u(p):
        a, b = sums(p)
        res = op_l(p)
        res[0] += a
        res[1] -= b
        return res

    def op_k(p):
        a, b = sums(p)
        res = [-2 * c for c in op_l(p)]
        res[0] += b - a
        res[1] += b
        return res

    def add(dst, src):
        if len(dst) < len(src):
            dst = dst + [zero] * (len(src) - len(dst))
        for i, c in enumerate(src):
            dst[i] += c
        return dst

    state = {0: [Decimal(1)]}
    for _ in range(n - 1):
        new = {}
        for s, p in state.items():
            new[s] = add(new.get(s, []), op_k(p))
            new[s + 1] = add(new.get(s + 1, []), op_u(p))
            new[s - 1] = add(new.get(s - 1, []), op_l(p))
        state = new
    ans = sum(c / (k + 1) for k, c in enumerate(state[0]))
    out = f"{ans:.10f}"
    print(out)
    return out


if __name__ == "__main__":
    solve()
