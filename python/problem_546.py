"""Problem 546: Sum over k=2..10 of f_k(10^14) modulo 1,000,000,007, where f_k(0)=1 and f_k(n)=f_k(n-1)+f_k(floor(n/k)).
https://projecteuler.net/problem=546
Approach: For moments M_p(n) = sum_{t<=n} t^p f_k(t), expanding f_k(t) as a sum over earlier terms and grouping by floor(i/k) expresses M_p(n) through moments up to order p+1 at floor(n/k), with polynomial coefficients from Faulhaber formulas; recursion therefore raises the moment order by one per level while n shrinks by a factor k.
"""
MOD = 1_000_000_007
MAXP = 80
BASE = 2000

# Binomial coefficients modulo MOD.
_BINOM = [[0] * (MAXP + 2) for _ in range(MAXP + 2)]
for _i in range(MAXP + 2):
    _BINOM[_i][0] = _BINOM[_i][_i] = 1
    for _j in range(1, _i):
        _BINOM[_i][_j] = (_BINOM[_i - 1][_j - 1] + _BINOM[_i - 1][_j]) % MOD

# Bernoulli numbers (standard convention B_1 = -1/2).
_BERNOULLI = [0] * (MAXP + 1)
_BERNOULLI[0] = 1
for _m in range(1, MAXP + 1):
    _s = sum(_BINOM[_m + 1][_i] * _BERNOULLI[_i] for _i in range(_m)) % MOD
    _BERNOULLI[_m] = (-_s * pow(_BINOM[_m + 1][_m], -1, MOD)) % MOD

# _H[p] = coefficients (low to high) of H_p(x) = sum_{t=0}^x t^p.
_H = []
for _p in range(MAXP + 1):
    if _p == 0:
        _H.append([1, 1])
        continue
    _coeff = [0] * (_p + 2)
    _inv = pow(_p + 1, -1, MOD)
    for _s in range(_p + 1):
        _b = (MOD + 1) // 2 if _s == 1 else _BERNOULLI[_s]  # B_1 = +1/2 here
        _coeff[_p + 1 - _s] = (
            _coeff[_p + 1 - _s] + _inv * _BINOM[_p + 1][_s] * _b
        ) % MOD
    _H.append(_coeff)


def _polyval(coeff, x):
    x %= MOD
    result = 0
    for a in reversed(coeff):
        result = (result * x + a) % MOD
    return result


def _moments_and_value(n, order, k):
    """Return ([M_0(n), ..., M_order(n)], f_k(n)) modulo MOD."""
    if n <= BASE:
        f = [0] * (n + 1)
        f[0] = 1
        for t in range(1, n + 1):
            f[t] = (f[t - 1] + f[t // k]) % MOD
        moments = [0] * (order + 1)
        for t in range(n + 1):
            power = 1
            for p in range(order + 1):
                moments[p] = (moments[p] + power * f[t]) % MOD
                power = power * t % MOD
        return moments, f[n]

    q, r = divmod(n, k)
    moments_q, f_q = _moments_and_value(q, order + 1, k)
    # S_e = sum_{s=0}^{k-1} (s-1)^e, used expanding H_p(kj+s-1) in j.
    power_sums = [
        sum(pow(s - 1, e, MOD) for s in range(k)) % MOD for e in range(order + 2)
    ]
    k_powers = [pow(k, u, MOD) for u in range(order + 2)]
    moments = [0] * (order + 1)
    for p in range(order + 1):
        # C_p(j) = sum_{s=0}^{k-1} [H_p(n) - H_p(kj+s-1)], as a polynomial in j.
        coeff = [0] * (p + 2)
        coeff[0] = (coeff[0] + k * _polyval(_H[p], n)) % MOD
        for t, h in enumerate(_H[p]):
            if h == 0:
                continue
            for u in range(t + 1):
                coeff[u] = (
                    coeff[u]
                    - h * _BINOM[t][u] % MOD * k_powers[u] % MOD * power_sums[t - u]
                ) % MOD
        total = sum(coeff[t] * moments_q[t] for t in range(p + 2)) % MOD
        # The j = q block is partial (s = 0..r) rather than full.
        c_partial = sum(
            _polyval(_H[p], n) - _polyval(_H[p], k * q + s - 1)
            for s in range(r + 1)
        ) % MOD
        moments[p] = (total + (c_partial - _polyval(coeff, q)) * f_q) % MOD
    f_n = (k * (moments_q[0] - f_q) + (r + 1) * f_q) % MOD
    return moments, f_n


def f(k, n):
    return _moments_and_value(n, 0, k)[1]


def solve():
    return sum(f(k, 10**14) for k in range(2, 11)) % MOD


if __name__ == "__main__":
    print(solve())
