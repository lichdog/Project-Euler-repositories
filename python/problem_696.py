"""Problem 696: Number of winning Mahjong hands w(10^8, 10^8, 30) modulo 1e9+7.
https://projecteuler.net/problem=696
Approach: For one suit, let A_u(n) count tile-count vectors on n ranks decomposing into u triples and B_u(n) those decomposing into u triples and a pair. Scanning ranks while tracking the set of all partial decompositions consistent with the counts seen (subset construction, so hands with several decompositions count once) gives A_u and B_u at moderate n; for fixed u they are polynomials in n of degrees u and u+1 once n is large, so Lagrange interpolation evaluates them at n = 10^8. Combining s labelled suits is then s * [x^t] B(x) A(x)^(s-1), evaluated by series logarithm/exponentiation.
"""
from collections import defaultdict

MOD = 1_000_000_007
T = 30
# Interpolation points start here; a configuration of at most 30 triples
# and a pair has clusters of total width plus gaps below this bound, so
# the counts are given by their polynomials from this n onward.
N0 = 130
NMAX = N0 + T + 2


def _transition(mask, c):
    """Advance the set of partial decompositions by one rank with c tiles.

    A partial decomposition is (s_prev, s_cur, pair_used): numbers of
    chows starting at the previous two ranks, and whether the pair has
    been placed.  At the new rank, c = s_prev + s_cur + s_new + 3p + 2q
    where p, q indicate a pung and the pair at this rank.
    """
    new = 0
    m = mask
    while m:
        lsb = m & -m
        idx = lsb.bit_length() - 1
        m -= lsb
        pair = idx & 1
        s_prev, s_cur = (idx // 2) // 5, (idx // 2) % 5
        rem = c - s_prev - s_cur
        if rem < 0:
            continue
        for s_new in range(rem + 1):
            rest = rem - s_new
            for p in (0, 1):
                for q in (0, 1):
                    if pair and q:
                        continue
                    if 3 * p + 2 * q == rest:
                        new |= 1 << (((s_cur * 5 + s_new) * 2) + pair + q)
    return new


def _single_suit_counts():
    """A[n][u], B[n][u] for n up to NMAX, modulo MOD."""
    dp = {(1, 0): 1}  # (mask of partial decompositions, tiles so far)
    cache = {}
    a_vals, b_vals = [], []
    for n in range(NMAX + 1):
        a_row = [0] * (T + 1)
        b_row = [0] * (T + 1)
        for (mask, tiles), count in dp.items():
            # A finished hand needs no chow starting at the last two ranks.
            if mask & 1 and tiles % 3 == 0 and tiles // 3 <= T:
                a_row[tiles // 3] = (a_row[tiles // 3] + count) % MOD
            if mask & 2 and tiles % 3 == 2 and (tiles - 2) // 3 <= T:
                b_row[(tiles - 2) // 3] = (b_row[(tiles - 2) // 3] + count) % MOD
        a_vals.append(a_row)
        b_vals.append(b_row)
        if n == NMAX:
            break
        ndp = defaultdict(int)
        for (mask, tiles), count in dp.items():
            for c in range(5):
                if tiles + c > 3 * T + 2:
                    continue
                key = (mask, c)
                nmask = cache.get(key)
                if nmask is None:
                    nmask = _transition(mask, c)
                    cache[key] = nmask
                if nmask:
                    ndp[(nmask, tiles + c)] = \
                        (ndp[(nmask, tiles + c)] + count) % MOD
        dp = ndp
    return a_vals, b_vals


def _interpolate(ys, x0, x):
    """Value at x of the polynomial through (x0+i, ys[i]), modulo MOD."""
    result = 0
    for i, y in enumerate(ys):
        num = den = 1
        for j in range(len(ys)):
            if j == i:
                continue
            num = num * (x - (x0 + j)) % MOD
            den = den * (i - j) % MOD
        result = (result + y * num * pow(den, -1, MOD)) % MOD
    return result


def _series_power(a, exponent, t):
    """First t+1 coefficients of a(x)^exponent, where a[0] = 1."""
    # log a, via a'/a
    log_a = [0] * (t + 1)
    quotient = [0] * (t + 1)
    for i in range(t + 1):
        rhs = (i + 1) * (a[i + 1] if i + 1 <= t else 0)
        quotient[i] = (rhs - sum(a[j] * quotient[i - j]
                                 for j in range(1, i + 1))) % MOD
    for i in range(1, t + 1):
        log_a[i] = quotient[i - 1] * pow(i, -1, MOD) % MOD
    log_p = [x * (exponent % MOD) % MOD for x in log_a]
    p = [0] * (t + 1)
    p[0] = 1
    for i in range(1, t + 1):
        p[i] = sum(j * log_p[j] * p[i - j]
                   for j in range(1, i + 1)) * pow(i, -1, MOD) % MOD
    return p


def solve(n=10 ** 8, s=10 ** 8, t=T):
    a_vals, b_vals = _single_suit_counts()
    a = [_interpolate([a_vals[N0 + i][u] for i in range(u + 1)],
                      N0, n % MOD) for u in range(t + 1)]
    b = [_interpolate([b_vals[N0 + i][u] for i in range(u + 2)],
                      N0, n % MOD) for u in range(t + 1)]
    power = _series_power(a, s - 1, t)
    coeff = sum(b[u] * power[t - u] for u in range(t + 1)) % MOD
    return s % MOD * coeff % MOD


if __name__ == "__main__":
    print(solve())
