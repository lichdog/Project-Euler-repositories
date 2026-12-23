"""A Messy Dinner.

Sum over n=2..2021 of the number of alternating-gender seatings of n
families of four around a circular table in which no family occupies
four consecutive seats, modulo 1,000,000,007.

Approach: inclusion-exclusion over the set of families forced to sit in
a block of four consecutive seats.  For a specified set of k families,
with the gender pattern fixed, the blocks are k labelled disjoint arcs
of length 4 on a cycle of length 4n: there are
(4n/(4n-3k)) * C(4n-3k, k) * k! placements (choose the gaps between
blocks), 4^k internal arrangements, and ((2n-2k)!)^2 ways to seat the
rest.  Doubling for the two gender patterns and summing with signs
gives M(n); this reproduces M(2), M(3), M(10) and S(10).

Answer: 867150922
https://projecteuler.net/problem=746
"""

MOD = 1_000_000_007
N = 2021


def solve():
    maxf = 4 * N
    fact = [1] * (maxf + 1)
    for i in range(1, maxf + 1):
        fact[i] = fact[i - 1] * i % MOD
    invfact = [1] * (maxf + 1)
    invfact[maxf] = pow(fact[maxf], MOD - 2, MOD)
    for i in range(maxf, 0, -1):
        invfact[i - 1] = invfact[i] * i % MOD

    inv = [1] * (maxf + 1)
    for i in range(2, maxf + 1):
        inv[i] = MOD - MOD // i * inv[MOD % i] % MOD

    def comb(nn, kk):
        return fact[nn] * invfact[kk] % MOD * invfact[nn - kk] % MOD

    def m_of(n):
        total = 0
        fall = 1  # (n)_k
        pow4 = 1
        for k in range(n + 1):
            if k:
                fall = fall * (n - k + 1) % MOD
                pow4 = pow4 * 4 % MOD
            bracket = (4 * n) * inv[4 * n - 3 * k] % MOD
            bracket = bracket * comb(4 * n - 3 * k, k) % MOD
            term = fall * pow4 % MOD
            term = term * fact[2 * n - 2 * k] % MOD * fact[2 * n - 2 * k] % MOD
            term = term * bracket % MOD
            total = (total - term) % MOD if k % 2 else (total + term) % MOD
        return 2 * total % MOD

    assert m_of(2) == 896
    assert m_of(3) == 890880
    assert m_of(10) == 170717180
    ans = sum(m_of(n) for n in range(2, N + 1)) % MOD
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
