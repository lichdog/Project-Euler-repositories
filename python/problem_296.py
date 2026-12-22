"""Problem 296: Count integer-sided triangles of perimeter at most 100000 for which a constructed segment has integer length.
Approach: The segment length is ac/(a+b); writing a, b with their gcd removed turns integrality into a divisibility condition, counted by Mobius inversion over a floor-sum formula evaluated with NumPy.
Answer: 1137208419
"""
import numpy as np

def _floor_sum(n, m, a, b):
    # Sum over 0 <= i < n of floor((a*i+b)/m), elementwise on arrays.
    ans = np.zeros_like(n)
    idx = np.arange(len(n))
    while len(idx):
        nn, mm, aa, bb = n[idx], m[idx], a[idx], b[idx]
        ans[idx] += (nn - 1) * nn * (aa // mm) // 2
        aa = aa % mm
        ans[idx] += nn * (bb // mm)
        bb = bb % mm
        y = aa * nn + bb
        keep = y >= mm
        if not keep.any():
            break
        idx = idx[keep]
        n[idx] = y[keep] // mm[keep]
        b[idx] = y[keep] % mm[keep]
        m[idx] = aa[keep]
        a[idx] = mm[keep]
    return ans

def _f(x):
    if x < 3:
        return 0
    s_list, g_list = [], []
    for s in range(1, x // 3 + 1):
        gmax = 2 * (x // s) // 3
        if gmax >= 2:
            g_list.append(np.arange(2, gmax + 1, dtype=np.int64))
            s_list.append(np.full(gmax - 1, s, dtype=np.int64))
    s = np.concatenate(s_list)
    g = np.concatenate(g_list)
    t_max = g // 2
    t0 = np.maximum(1, 2 * g - x // s)
    cnt = t_max - t0 + 1
    sum_ceil = _floor_sum(cnt.copy(), g.copy(), s.copy(), s * t0 + g - 1)
    return int((cnt * (s // 2 + 1) - sum_ceil).sum())

def solve():
    p = 100000
    n = p // 3
    mu = np.ones(n + 1, dtype=np.int64)
    mu[0] = 0
    primes = []
    is_comp = np.zeros(n + 1, bool)
    for i in range(2, n + 1):
        if not is_comp[i]:
            primes.append(i)
            mu[i] = -1
        for prime in primes:
            if i * prime > n:
                break
            is_comp[i * prime] = True
            if i % prime == 0:
                mu[i * prime] = 0
                break
            mu[i * prime] = -mu[i]
    coeff = {}
    for e in range(1, n + 1):
        if mu[e]:
            x = p // e
            coeff[x] = coeff.get(x, 0) + int(mu[e])
    return sum(c * _f(x) for x, c in coeff.items() if c)

if __name__ == "__main__":
    print(solve())
