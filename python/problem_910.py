"""Problem 910: Last nine digits of F(12,345678,9012345,678,90) for nested S/Z/A combinator expressions.
Approach: D_i = S^i(S) has numeral-transform phi_i(m)=m^i(m+1). Writing Phi_0 for the transform of D_a(D_b) applied onwards gives Phi_0(m)=f^{b+1}(m f(m)) with f(m)=m^c(m+1), and Phi_a(m)=Phi_{a-1}^{b}(m Phi_{a-1}(m)). Modulo 2^9 the value is 0; modulo 5^9 each Phi_a permutes the disc 1 mod 5, so its values on the whole disc are built level by level with numpy permutation exponentiation, and the required point is evaluated by recursion.
Answer: 547480666
Link: https://projecteuler.net/problem=910
"""
from functools import lru_cache

import numpy as np

A_PAR, B_PAR, C_PAR, D_PAR, E_PAR = 12, 345678, 9012345, 678, 90
MOD5 = 5 ** 9
N_DISC = 5 ** 8


def _perm_power(p, t):
    result = np.arange(len(p), dtype=np.int64)
    base = p.copy()
    while t:
        if t & 1:
            result = base[result]
        base = base[base]
        t >>= 1
    return result


def _fc_array(x):
    result = np.ones_like(x)
    base = x % MOD5
    exp = C_PAR
    while exp:
        if exp & 1:
            result = result * base % MOD5
        base = base * base % MOD5
        exp >>= 1
    return result * (x + 1) % MOD5


def solve():
    idx = np.arange(N_DISC, dtype=np.int64)
    x1 = 1 + 5 * idx
    x2 = 2 + 5 * idx
    fc1 = _fc_array(x1)
    fc2 = _fc_array(x2)
    # Permutation induced by f on discs 1 mod 5 (indices 0..N-1) and
    # 2 mod 5 (indices N..2N-1); f swaps the discs.
    perm = np.empty(2 * N_DISC, dtype=np.int64)
    perm[:N_DISC] = N_DISC + (fc1 - 2) // 5
    perm[N_DISC:] = (fc2 - 1) // 5
    fc_pow = _perm_power(perm, B_PAR + 1)
    # Phi_0 on disc 1 mod 5: Phi_0(y) = f^{b+1}(y f(y)).
    g = x1 * fc1 % MOD5
    phi_arrays = [fc_pow[N_DISC + (g - 2) // 5]]
    phi_pow_b = []
    phi_pow_bminus1 = []
    for level in range(A_PAR):
        p = phi_arrays[level]
        pb = _perm_power(p, B_PAR)
        phi_pow_b.append(pb)
        inv = np.empty_like(p)
        inv[p] = idx
        phi_pow_bminus1.append(inv[pb])
        if level < A_PAR - 1:
            z = x1 * (1 + 5 * p) % MOD5
            phi_arrays.append(pb[(z - 1) // 5])

    def fc_scalar(x):
        return pow(int(x), C_PAR, MOD5) * (int(x) + 1) % MOD5

    def phi0_scalar(x):
        gg = int(x) * fc_scalar(x) % MOD5
        if gg % 5 == 1:
            u = (gg - 1) // 5
        else:
            u = N_DISC + (gg - 2) // 5
        res = int(fc_pow[u])
        return 1 + 5 * res if res < N_DISC else 2 + 5 * (res - N_DISC)

    @lru_cache(maxsize=None)
    def eval_phi(level, x):
        x %= MOD5
        if level == 0:
            return phi0_scalar(x)
        if x % 5 == 1 and level < A_PAR:
            return int(1 + 5 * phi_arrays[level][(x - 1) // 5])
        z = x * eval_phi(level - 1, x) % MOD5
        return apply_power(level - 1, B_PAR, z)

    @lru_cache(maxsize=None)
    def apply_power(level, t, z):
        if t == 0:
            return z
        if z % 5 == 1:
            if t == B_PAR:
                return int(1 + 5 * phi_pow_b[level][(z - 1) // 5])
            if t == B_PAR - 1:
                return int(1 + 5 * phi_pow_bminus1[level][(z - 1) // 5])
            raise ValueError(t)
        return apply_power(level, t - 1, eval_phi(level, z))

    value_mod5 = eval_phi(A_PAR, D_PAR)
    # Value is 0 modulo 512; combine by CRT.
    t = value_mod5 * pow(512, -1, MOD5) % MOD5
    value_mod_1e9 = 512 * t
    return f"{(value_mod_1e9 + E_PAR) % 10**9:09d}"


if __name__ == "__main__":
    print(solve())
