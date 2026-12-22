"""Problem 490: Sum of cubes of Hamiltonian-path counts in a graph where vertices within distance three are adjacent, modulo 10^9.
https://projecteuler.net/problem=490
Approach: A plug DP over a three-vertex frontier gives an order-8 recurrence for the path counts; cubing gives an order-120 recurrence, recovered by Berlekamp-Massey modulo several primes and CRT, and the prefix sum is evaluated by linear-recurrence exponentiation.
"""
from itertools import permutations

MOD = 10**9
F_REC = [2, -1, 2, 1, 1, 0, -1, -1]


def initial_f():
    values = []
    for n in range(1, 9):
        if n == 1:
            values.append(1)
            continue
        count = 0
        for middle in permutations(range(2, n)):
            path = (1,) + middle + (n,)
            if all(abs(path[i + 1] - path[i]) <= 3 for i in range(n - 1)):
                count += 1
        values.append(count)
    return values


def f_values(count, mod=None):
    values = initial_f()
    while len(values) < count:
        nxt = sum(c * values[-i - 1] for i, c in enumerate(F_REC))
        values.append(nxt % mod if mod else nxt)
    return values[:count]


def berlekamp_massey(s, p):
    C = [1]
    B = [1]
    L = 0
    m = 1
    b = 1
    for n in range(len(s)):
        d = s[n] % p
        for i in range(1, L + 1):
            d = (d + C[i] * s[n - i]) % p
        if d == 0:
            m += 1
            continue
        T = C[:]
        coef = d * pow(b, -1, p) % p
        if len(C) < len(B) + m:
            C += [0] * (len(B) + m - len(C))
        for i in range(len(B)):
            C[i + m] = (C[i + m] - coef * B[i]) % p
        if 2 * L <= n:
            L = n + 1 - L
            B = T
            b = d
            m = 1
        else:
            m += 1
    return L, C


def cube_recurrence():
    primes = [998244353, 1000000007, 1004535809, 104857601]
    polys = []
    for p in primes:
        g = [pow(v, 3, p) for v in f_values(400, p)]
        order, C = berlekamp_massey(g, p)
        if order != 120:
            raise AssertionError(order)
        polys.append(C)
    coeffs = []
    for i in range(1, 121):
        x = polys[0][i]
        modulus = primes[0]
        for j in range(1, len(primes)):
            p = primes[j]
            t = ((polys[j][i] - x) * pow(modulus % p, -1, p)) % p
            x += modulus * t
            modulus *= p
        if x > modulus // 2:
            x -= modulus
        coeffs.append(-x)  # g(n) = sum coeffs[i-1] * g(n-i)
    return coeffs


def linear_rec_nth(initial, rec, n, mod):
    k = len(rec)
    if n < k:
        return initial[n] % mod
    rec = [c % mod for c in rec]

    def combine(a, b):
        res = [0] * (2 * k - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        res[i + j] = (res[i + j] + ai * bj) % mod
        for i in range(2 * k - 2, k - 1, -1):
            coef = res[i]
            if coef:
                for j in range(1, k + 1):
                    res[i - j] = (res[i - j] + coef * rec[j - 1]) % mod
        return res[:k]

    result = [1] + [0] * (k - 1)
    base = [0, 1] + [0] * (k - 2)
    exp = n
    while exp:
        if exp & 1:
            result = combine(result, base)
        base = combine(base, base)
        exp >>= 1
    return sum(result[i] * initial[i] for i in range(k)) % mod


def S(limit):
    rec_g = cube_recurrence()
    # Prefix sums satisfy the recurrence with characteristic polynomial
    # (x-1) times that of g.
    rec_s = [1 + rec_g[0]]
    rec_s += [rec_g[i] - rec_g[i - 1] for i in range(1, 120)]
    rec_s.append(-rec_g[-1])
    initial = [0]
    running = 0
    for v in f_values(120, MOD):
        running = (running + pow(v, 3, MOD)) % MOD
        initial.append(running)
    return linear_rec_nth(initial, rec_s, limit, MOD)


def solve():
    return S(10**14)


if __name__ == "__main__":
    print(solve())
