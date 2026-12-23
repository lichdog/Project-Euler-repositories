"""Project Euler 851: SOP and POS.
https://projecteuler.net/problem=851

Summary: evaluate a divisor-sum generating-function coefficient at a factorial.
Approach: for one coordinate the generating function is 2*sum sigma_1(m)q^m,
so R_n is a coefficient of its n-th power, a quasimodular form.  Hence, for
n=6, R_6(M) is a linear combination of M^j*sigma_k(M) (odd k<=11, bounded j)
and Ramanujan's tau(M).  The 22 coefficients are fitted modulo 1e9+7 from
direct series coefficients and verified on 200 values; the same fit for n=2
reproduces the given R_2(100!) check.  Sigma values at 10000! come from its
prime factorisation, tau(p) from the logarithmic derivative of Delta, and
tau at prime powers from the Hecke recurrence.
Answer: 726358482
"""

import numpy as np

MOD = 1_000_000_007


def sigma_series(limit, k):
    out = [0] * (limit + 1)
    for d in range(1, limit + 1):
        dk = pow(d, k, MOD)
        for m in range(d, limit + 1, d):
            out[m] = (out[m] + dk) % MOD
    return out


def r_series(n, limit):
    sig = sigma_series(limit, 1)
    f = [0] + [2 * sig[m] % MOD for m in range(1, limit + 1)]
    r = [1] + [0] * limit
    for _ in range(n):
        nxt = [0] * (limit + 1)
        for i in range(limit + 1):
            if r[i]:
                ri = r[i]
                for j in range(1, limit - i + 1):
                    nxt[i + j] = (nxt[i + j] + ri * f[j]) % MOD
        r = nxt
    return r


def tau_series(limit):
    """tau[0..limit] modulo MOD, via m*d_m = -24*sum sigma_1(k)d_{m-k}."""
    sig = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for m in range(d, limit + 1, d):
            sig[m] += d
    sig_np = np.array(sig, dtype=np.int64)
    dcoef = np.zeros(limit, dtype=np.int64)
    if limit:
        dcoef[0] = 1
    inv = [0] * (limit + 1)
    if limit >= 1:
        inv[1] = 1
    for i in range(2, limit + 1):
        inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
    for m in range(1, limit):
        s = int(np.dot(sig_np[1:m + 1], dcoef[m - 1::-1]) % MOD)
        dcoef[m] = (-24 * s) % MOD * inv[m] % MOD
    tau = [0] * (limit + 1)
    for m in range(limit):
        tau[m + 1] = int(dcoef[m])
    return tau


def basis_specs(n):
    specs = []
    for k in range(1, 2 * n, 2):
        for j in range(n - (k - 1) // 2):
            specs.append(("sig", k, j))
    if n >= 6:
        specs.append(("tau", 0, 0))
    return specs


def fit(n, limit=200):
    specs = basis_specs(n)
    series = r_series(n, limit)
    tau = tau_series(limit)
    sig = {k: sigma_series(limit, k) for k in range(1, 2 * n, 2)}
    rows = []
    for m in range(1, limit + 1):
        row = [pow(m, j, MOD) * sig[k][m] % MOD if typ == "sig" else tau[m]
                for typ, k, j in specs]
        row.append(series[m])
        rows.append(row)
    # Gaussian elimination, keeping every row for an over-determined check.
    where = [-1] * len(specs)
    r = 0
    for col in range(len(specs)):
        piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        where[col] = r
        inv = pow(rows[r][col], MOD - 2, MOD)
        rows[r] = [x * inv % MOD for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [(x - factor * y) % MOD for x, y in zip(rows[i], rows[r])]
        r += 1
    coef = [rows[where[i]][-1] if where[i] >= 0 else 0 for i in range(len(specs))]
    assert r == len(specs)
    # Re-verify against a fresh direct series.
    fresh = r_series(n, limit)
    for m in range(1, limit + 1):
        val = 0
        for c, (typ, k, j) in zip(coef, specs):
            term = pow(m, j, MOD) * sig[k][m] if typ == "sig" else tau[m]
            val = (val + c * term) % MOD
        assert val == fresh[m]
    return specs, coef


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return [i for i in range(limit + 1) if sieve[i]]


def geom_sum(ratio, e):
    """1 + ratio + ... + ratio**e modulo MOD."""
    if e == 0:
        return 1
    if e % 2 == 1:
        half = geom_sum(ratio, e // 2)
        return half * (1 + pow(ratio, e // 2 + 1, MOD)) % MOD
    half = geom_sum(ratio, e // 2 - 1)
    return (half * (1 + pow(ratio, e // 2, MOD)) + pow(ratio, e, MOD)) % MOD


def eval_factorial(n, specs, coef, fact_arg):
    exps = []
    for p in primes_upto(fact_arg):
        e, q = 0, fact_arg
        while q >= p:
            q //= p
            e += q
        exps.append((p, e))
    m_mod = 1
    for i in range(2, fact_arg + 1):
        m_mod = m_mod * i % MOD
    sigk = {}
    for k in range(1, 2 * n, 2):
        val = 1
        for p, e in exps:
            val = val * geom_sum(pow(p, k, MOD), e) % MOD
        sigk[k] = val
    tau_val = None
    if n >= 6:
        tau_p = tau_series(fact_arg)
        tau_val = 1
        for p, e in exps:
            if e == 0:
                t = 1
            elif e == 1:
                t = tau_p[p]
            else:
                t_prev, t_cur = 1, tau_p[p]
                p11 = pow(p, 11, MOD)
                for _ in range(2, e + 1):
                    t_prev, t_cur = t_cur, (tau_p[p] * t_cur - p11 * t_prev) % MOD
                t = t_cur
            tau_val = tau_val * t % MOD
    total = 0
    for c, (typ, k, j) in zip(coef, specs):
        term = pow(m_mod, j, MOD) * sigk[k] if typ == "sig" else tau_val
        total = (total + c * term) % MOD
    return total


def solve():
    # Given examples: R_1(10)=36, R_2(100)=1873044, R_2(100!) check.
    assert r_series(1, 10)[10] == 36
    assert r_series(2, 100)[100] == 1873044
    specs2, coef2 = fit(2)
    assert eval_factorial(2, specs2, coef2, 100) == 446575636
    specs6, coef6 = fit(6)
    ans = eval_factorial(6, specs6, coef6, 10000)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
