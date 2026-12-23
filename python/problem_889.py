"""Blancmange-function values at rational points, modulo a prime.

https://projecteuler.net/problem=889

Approach: let D = 2^k+1 and A = (2^t+1)^r, so the point is
x = A/D.  From T(x) = s(x) + T(2x)/2, where s is the distance
to the nearest integer, and 2^k x = -x (mod 1), unrolling the
recurrence over one period gives
    F(k,t,r) = sum_{m=1}^k C_m,
where, with B_m = sum_{j: tj<m} C(r,j) 2^(tj) (the part of the
binomial expansion of A below 2^m) and rem = B_m mod 2^m,
    C_m = A                    if rem = 0,
          D*rem - A            if 0 < rem <= 2^(m-1),
          D*(2^m-rem) + A      if rem > 2^(m-1),
provided rt < k.  For the target parameters r=62 and t is huge,
so B_m is constant (= P_j, the partial binomial sum) on each
interval tj < m <= t(j+1), j=0..61.  On such an interval only
the first 59 values of s=m-tj need individual treatment
(C(62,j) < 2^59); for the remaining t-59 values rem = P_j and
the contribution is the constant D*P_j-A.  The final interval
rt < m <= k contributes D*(2^(rt+1)-A)+A once and then the
constant 2^k*A repeated k-rt-1 times.  Everything is evaluated
modulo 1000062031.  Checks: F(3,1,1)=42, F(13,3,3)=23093880,
and F(103,13,6) mod 1000062031 = 878922518, all by the exact
per-m formula above.

Answer: 424315113
"""
import math

MOD = 1000062031


def F_exact(k, t, r):
    """Exact F(k,t,r) by the per-m formula; requires r*t < k."""
    assert r * t < k
    D = (1 << k) + 1
    A = ((1 << t) + 1) ** r
    total = 0
    for m in range(1, k + 1):
        B = sum(math.comb(r, j) << (t * j) for j in range(r + 1) if t * j < m)
        rem = B % (1 << m)
        if rem == 0:
            total += A
        elif rem <= (1 << (m - 1)):
            total += D * rem - A
        else:
            total += D * ((1 << m) - rem) + A
    return total


def F_target(k, t, r):
    """F(k,t,r) mod MOD for r=62 and huge t, by grouping intervals."""
    assert r * t < k and t > r
    D = (pow(2, k, MOD) + 1) % MOD
    A = pow(pow(2, t, MOD) + 1, r, MOD)
    total = 0
    # P_j = sum_{i=0}^j C(r,i) 2^(ti), maintained modulo MOD
    P = 0
    for j in range(r):
        P = (P + math.comb(r, j) * pow(2, t * j, MOD)) % MOD
        # first 59 values of s = m - t*j
        lower = (P - math.comb(r, j) * pow(2, t * j, MOD)) % MOD
        for s in range(1, 60):
            m = t * j + s
            rem_mod = (lower + (math.comb(r, j) % (1 << s))
                       * pow(2, t * j, MOD)) % MOD
            if j == 0:
                small = True  # rem = 1
            else:
                small = (math.comb(r, j) % (1 << s)) < (1 << (s - 1))
            if small:
                total = (total + D * rem_mod - A) % MOD
            else:
                total = (total + D * (pow(2, m, MOD) - rem_mod) + A) % MOD
        # remaining t-59 values: constant contribution D*P_j - A
        total = (total + (t - 59) % MOD * (D * P - A)) % MOD
    # final interval
    total = (total + D * (pow(2, r * t + 1, MOD) - A) + A) % MOD
    total = (total + (k - r * t - 1) % MOD * pow(2, k, MOD) * A) % MOD
    return total


def solve():
    assert F_exact(3, 1, 1) == 42
    assert F_exact(13, 3, 3) == 23093880
    assert F_exact(103, 13, 6) % MOD == 878922518
    return F_target(10 ** 18 + 31, 10 ** 14 + 31, 62)


if __name__ == "__main__":
    print(solve())
