"""Problem 1016: T(123456789) modulo 1234567891 for squareful matrices.
Approach: Building a squareful matrix square by square, the endpoint of the
path is always a corner, and each expansion adds an L-shaped border traversed
from one end to the other.  If the endpoint is on the anti-diagonal, every
expansion shifts the diagonal by 0 and adds a fixed amount to the trace.
If it is on the main diagonal, expansions shift the diagonal by +-1; writing
F_k[t] for the total, over all such paths, of the sum of entries on diagonal
t of the k-by-k square gives an O(k) transition per k, hence the total trace
a_m for m up to 500 by DP (reproducing T(2), T(12) and T(123)).  The sequence
a_m satisfies a linear recurrence with polynomial coefficients of order 6 and
degree 2, found by linear algebra from the DP values and validated against
all DP values up to m=500.  Embedded C then iterates that recurrence to
m=123456789, using finite differences for the quadratic coefficients and
batch inversion for the leading coefficient (whose roots modulo the prime
lie outside the iteration range).
Answer: 614306215
Link: https://projecteuler.net/problem=1016
"""
import pathlib
import subprocess
import tempfile

MOD = 1234567891
N_TARGET = 123456789

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const long long MOD = 1234567891LL;
static long long modpow(long long a, long long e) {
    long long r = 1;
    while (e) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
int main(void) {
    long long N;
    if (scanf("%lld", &N) != 1) return 1;
    long long coef[7][3];
    for (int i = 0; i < 7; i++)
        for (int j = 0; j < 3; j++)
            if (scanf("%lld", &coef[i][j]) != 1) return 1;
    long long hist[7];
    for (int i = 0; i < 7; i++)
        if (scanf("%lld", &hist[i]) != 1) return 1;
    long long T = 0;
    for (int i = 0; i < 7 && i < N; i++) T = (T + hist[i]) % MOD;
    if (N <= 7) { printf("%lld\n", T); return 0; }
    long long P[7], D[7], two_a[7];
    long long m = 8;
    for (int i = 0; i < 7; i++) {
        P[i] = (coef[i][0] + coef[i][1] * m + coef[i][2] * m * m) % MOD;
        D[i] = (coef[i][1] + coef[i][2] * (2 * m + 1)) % MOD;
        two_a[i] = (2 * coef[i][2]) % MOD;
    }
    const int B = 1 << 20;
    long long *p0 = malloc(B * sizeof(long long));
    long long *pref = malloc(B * sizeof(long long));
    long long *invp0 = malloc(B * sizeof(long long));
    while (m <= N) {
        long long block_end = m + B - 1;
        if (block_end > N) block_end = N;
        int blen = (int)(block_end - m + 1);
        long long p = P[0], d = D[0];
        for (int i = 0; i < blen; i++) {
            p0[i] = p;
            pref[i] = p * (i ? pref[i - 1] : 1) % MOD;
            p += d; if (p >= MOD) p -= MOD;
            d += two_a[0]; if (d >= MOD) d -= MOD;
        }
        long long invprod = modpow(pref[blen - 1], MOD - 2);
        for (int i = blen - 1; i >= 0; i--) {
            invp0[i] = invprod * (i ? pref[i - 1] : 1) % MOD;
            invprod = invprod * p0[i] % MOD;
        }
        for (int i = 0; i < blen; i++) {
            unsigned __int128 s = 0;
            for (int j = 1; j <= 6; j++)
                s += (unsigned __int128)(unsigned long long)P[j] *
                     (unsigned long long)hist[7 - j];
            long long am = (MOD - (long long)(s % MOD)) * invp0[i] % MOD;
            T += am; if (T >= MOD) T -= MOD;
            memmove(hist, hist + 1, 6 * sizeof(long long));
            hist[6] = am;
            for (int j = 0; j < 7; j++) {
                P[j] += D[j]; if (P[j] >= MOD) P[j] -= MOD;
                D[j] += two_a[j]; if (D[j] >= MOD) D[j] -= MOD;
            }
            m++;
        }
    }
    printf("%lld\n", T);
    return 0;
}
"""


def compute_a(limit):
    """Total trace a_m (mod MOD) for m=1..limit by the diagonal DP."""
    # Main-diagonal paths: F[t] for t=-(k-1)..k-1, stored with offset.
    offset = limit + 2
    F = [0] * (2 * limit + 5)
    F[offset - 1] = 8
    F[offset] = 24
    F[offset + 1] = 8
    cnt_main = 4
    anti = 16
    cnt_anti = 4
    a = {1: 1, 2: 40}
    for k in range(2, limit):
        G = [0] * (2 * limit + 5)
        const = (2 * k * k + 2 * k + 2) % MOD
        mid = (k * k + k + 1) % MOD
        for t in range(-k, k + 1):
            bc = mid if t == -k else const if -k < t <= 0 else 0
            bd = mid if t == k else const if 0 <= t < k else 0
            G[offset + t] = (
                F[offset + t - 1] + F[offset + t + 1] + cnt_main * (bc + bd)
            ) % MOD
        F = G
        cnt_main = cnt_main * 2 % MOD
        anti = (2 * anti + cnt_anti * 2 * (k * k + k + 1)) % MOD
        cnt_anti = cnt_anti * 2 % MOD
        a[k + 1] = (F[offset] + anti) % MOD
    return a


def find_recurrence(a):
    """Order-6, degree-2 polynomial-coefficient recurrence for a_m."""
    order, degree = 6, 2
    ncols = (order + 1) * (degree + 1)
    rows = []
    for m in range(order + 2, 251):
        row = []
        for i in range(order + 1):
            for j in range(degree + 1):
                row.append(pow(m, j, MOD) * a[m - i] % MOD)
        rows.append(row)
    # Gaussian elimination to reduced row echelon form.
    pivots = []
    r = 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], MOD - 2, MOD)
        rows[r] = [x * inv % MOD for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                factor = rows[i][c]
                rows[i] = [
                    (rows[i][j] - factor * rows[r][j]) % MOD for j in range(ncols)
                ]
        pivots.append(c)
        r += 1
    free = [c for c in range(ncols) if c not in pivots]
    assert len(free) == 1, free
    vec = [0] * ncols
    vec[free[0]] = 1
    for i, c in enumerate(pivots):
        vec[c] = (-rows[i][free[0]]) % MOD
    coef = [vec[i * 3:(i + 1) * 3] for i in range(order + 1)]
    # Validate against all DP values.
    for m in range(order + 2, max(a) + 1):
        total = 0
        for i in range(order + 1):
            pi = sum(coef[i][j] * pow(m, j, MOD) for j in range(3)) % MOD
            total = (total + pi * a[m - i]) % MOD
        assert total == 0, m
    # Leading coefficient must not vanish in the iteration range.
    c0, b0, a0 = coef[0]
    disc = (b0 * b0 - 4 * a0 * c0) % MOD
    sqrt_disc = pow(disc, (MOD + 1) // 4, MOD)  # MOD % 4 == 3
    assert sqrt_disc * sqrt_disc % MOD == disc
    inv2a = pow(2 * a0, MOD - 2, MOD)
    for sign in (1, -1):
        root = (-b0 + sign * sqrt_disc) * inv2a % MOD
        assert not (8 <= root <= N_TARGET), root
    return coef


def solve():
    a = compute_a(500)
    total = 0
    checks = {}
    for m in range(1, 501):
        total = (total + a[m]) % MOD
        if m in (2, 12, 123):
            checks[m] = total
    assert checks == {2: 41, 12: 9063089, 123: 1139320302}, checks
    coef = find_recurrence(a)
    inp = f"{N_TARGET}\n"
    inp += "\n".join(" ".join(map(str, row)) for row in coef) + "\n"
    inp += " ".join(str(a[m]) for m in range(1, 8)) + "\n"
    with tempfile.TemporaryDirectory() as td:
        src = pathlib.Path(td) / "sol.c"
        exe = pathlib.Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.check_output([str(exe)], input=inp.encode())
    return int(out)


if __name__ == "__main__":
    print(solve())
