"""Problem 497: Sum of expected travel distances in a drunken Tower of Hanoi variant, last nine digits.
https://projecteuler.net/problem=497
Approach: Expected random-walk hitting times between rod positions are quadratic polynomials; the Hanoi recursion gives segment counts, so the resulting sequence in n satisfies a short linear recurrence recovered by Berlekamp-Massey modulo several primes and CRT.
"""
import itertools

MOD = 10**9
PERMS = list(itertools.permutations([0, 1, 2]))
PERM_INDEX = {p: i for i, p in enumerate(PERMS)}


def E_value(n, k, a, b, c, mod=None):
    pos = [a, b, c]

    def cost(x, y):
        if x == y:
            return 0
        p, q = pos[x], pos[y]
        value = (q - p) * (p + q - 2) if x < y else (p - q) * (2 * k - p - q)
        return value % mod if mod else value

    state = [0] * 12
    for idx, (S, T, X) in enumerate(PERMS):
        state[idx] = cost(X, S) + cost(S, T)
        state[6 + idx] = cost(T, S) + cost(S, T)
        if mod:
            state[idx] %= mod
            state[6 + idx] %= mod
    for _ in range(2, n + 1):
        new = [0] * 12
        for idx, (S, T, X) in enumerate(PERMS):
            add = cost(X, S) + cost(S, T)
            left = PERM_INDEX[(S, X, T)]
            right = PERM_INDEX[(X, T, S)]
            new[idx] = state[6 + left] + state[6 + right] + add
            new[6 + idx] = state[left] + state[6 + right] + add
            if mod:
                new[idx] %= mod
                new[6 + idx] %= mod
        state = new
    return state[PERM_INDEX[(0, 2, 1)]]


def sequence_value(n, mod):
    return E_value(
        n,
        pow(10, n, mod),
        pow(3, n, mod),
        pow(6, n, mod),
        pow(9, n, mod),
        mod=mod,
    )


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


def recurrence():
    primes = [998244353, 1000000007, 1004535809]
    polys = []
    for p in primes:
        order, C = berlekamp_massey(
            [sequence_value(n, p) for n in range(1, 121)], p
        )
        if order != 14:
            raise AssertionError(order)
        polys.append(C)
    coeffs = []
    for i in range(1, 15):
        x = polys[0][i]
        modulus = primes[0]
        for j in range(1, len(primes)):
            p = primes[j]
            t = ((polys[j][i] - x) * pow(modulus % p, -1, p)) % p
            x += modulus * t
            modulus *= p
        if x > modulus // 2:
            x -= modulus
        coeffs.append(-x)
    return coeffs


def solve():
    coeffs = recurrence()
    values = [sequence_value(n, MOD) for n in range(1, 15)]
    for n in range(15, 10001):
        values.append(
            sum(coeffs[i] * values[n - 2 - i] for i in range(14)) % MOD
        )
    # Spot-check the recurrence against direct evaluation.
    for n in range(15, 81):
        if values[n - 1] != sequence_value(n, MOD):
            raise AssertionError(n)
    return f"{sum(values) % MOD:09d}"


if __name__ == "__main__":
    print(solve())
