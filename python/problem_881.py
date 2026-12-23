"""Smallest n whose divisor graph has a level of size at least 10^4.

https://projecteuler.net/problem=881

Approach: if n = prod p_i^{e_i}, divisors at distance d from n
are those obtained by removing prime factors with total
exponent d, so the level sizes are the coefficients of
prod_i (1 + x + ... + x^{e_i}) and g(n) is the largest
coefficient.  For a given exponent multiset, n is minimised by
assigning larger exponents to smaller primes, so we search
nonincreasing exponent sequences e_1 >= e_2 >= ... assigned to
2,3,5,... .  The pattern (4,3,2,2,2,1,1,1,1,1,1,1) gives
n = 205702861096933200 with g(n) = 10130, an upper bound.
Branch and bound over exponent sequences with n below that
bound proves optimality: at a node with current largest
coefficient g and remaining log-budget B = log(best/n), future
prime factors q >= p (the next prime) with exponents f can
multiply g by at most prod(f+1), and log(f+1) <= f*log(2)
while the cost is f*log(q) >= f*log(p), so the total
multiplier is at most exp(B*log(2)/log(p)); if even that
cannot reach 10^4 the branch is pruned.  Checks: g(45)=2 and
g(5040)=12 from their exponent patterns.

Answer: 205702861096933200
"""
import math

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
TARGET = 10000


def g_of_exponents(exps):
    poly = [1]
    for a in exps:
        npoly = [0] * (len(poly) + a)
        s = 0
        for d in range(len(npoly)):
            if d < len(poly):
                s += poly[d]
            if d - a - 1 >= 0:
                s -= poly[d - a - 1]
            npoly[d] = s
        poly = npoly
    return max(poly)


def solve():
    assert g_of_exponents([2, 1]) == 2        # 45 = 3^2 * 5
    assert g_of_exponents([4, 2, 1, 1]) == 12  # 5040

    best = [205702861096933200]
    assert g_of_exponents([4, 3, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1]) >= TARGET

    def dfs(idx, prev_e, n, poly):
        g = max(poly)
        if g >= TARGET:
            if n < best[0]:
                best[0] = n
            return
        if idx >= len(PRIMES):
            return
        budget = math.log(best[0] / n)
        if budget <= 0:
            return
        mult = math.exp(budget * math.log(2) / math.log(PRIMES[idx]))
        if g * mult < TARGET * (1 - 1e-9):
            return
        p = PRIMES[idx]
        for ee in range(prev_e, 0, -1):
            nn = n * p ** ee
            if nn >= best[0]:
                continue
            npoly = [0] * (len(poly) + ee)
            s = 0
            for d in range(len(npoly)):
                if d < len(poly):
                    s += poly[d]
                if d - ee - 1 >= 0:
                    s -= poly[d - ee - 1]
                npoly[d] = s
            dfs(idx + 1, ee, nn, npoly)

    dfs(0, 60, 1, [1])
    return best[0]


if __name__ == "__main__":
    print(solve())
