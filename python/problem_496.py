"""Problem 496: Sum of side a over integer triangles with a bounded and an incenter/circumcenter length condition.
https://projecteuler.net/problem=496
Approach: The condition reduces to a^2=b(b+c), parametrised by coprime u<v<2u and a scale g; sum over g in closed form, directly for small u and by quotient intervals plus inclusion-exclusion for large u.
"""
from math import gcd, isqrt


def contribution(t, L):
    T = L // t
    return t * T * (T + 1) // 2


def distinct_prime_factors(limit):
    spf = list(range(limit + 1))
    for i in range(2, isqrt(limit) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    factors = [[] for _ in range(limit + 1)]
    for n in range(2, limit + 1):
        p = spf[n]
        m = n
        while m % p == 0:
            m //= p
        factors[n] = factors[m] + [p]
    return factors


def F(L):
    total = 0
    umax = isqrt(L - 1)
    u0 = min(2000, umax)
    for u in range(1, u0 + 1):
        v_high = min(2 * u - 1, L // u)
        for v in range(u + 1, v_high + 1):
            if gcd(u, v) == 1:
                total += contribution(u * v, L)
    if umax <= u0:
        return total
    factors = distinct_prime_factors(umax)
    for u in range(u0 + 1, umax + 1):
        v_low = u + 1
        v_high = min(2 * u - 1, L // u)
        if v_low > v_high:
            continue
        # Subset products of distinct prime factors, with Mobius signs,
        # for summing v coprime to u over an interval.
        subsets = [(1, 1)]
        for p in factors[u]:
            subsets += [(d * p, -sign) for d, sign in subsets]
        v = v_low
        while v <= v_high:
            T = L // (u * v)
            if T == 0:
                break
            v_end = min(v_high, L // (u * T))
            sum_v = 0
            for d, sign in subsets:
                k1 = (v + d - 1) // d
                k2 = v_end // d
                if k2 >= k1:
                    sum_v += sign * d * (k1 + k2) * (k2 - k1 + 1) // 2
            total += u * T * (T + 1) // 2 * sum_v
            v = v_end + 1
    return total


def solve():
    return F(10**9)


if __name__ == "__main__":
    print(solve())
