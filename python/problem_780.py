"""Tilings of rectangular tori by unit equilateral triangles.

https://projecteuler.net/problem=780

Approach: write n = 2m (odd n is impossible, by area/determinant
considerations below) and h = sqrt(3)/2.  In a tiling all triangles
have the same three edge directions.  Choose a direction in which
the edge lines run right across the torus; the tiling is then made
of strips of height h, the j-th strip being shifted by an offset
t_j.  Let theta in [0, pi) be the strip direction for an a-by-b
rectangle.  The two rectangle translations act on the strips by
row shifts r1 = -R and r2 = S (integers, R >= 0) and parallel
shifts u1 = a cos(theta), u2 = b sin(theta).  Hence
    R*u2 + S*u1 = m,        u1*u2 = 3*R*S/4,
and the offsets must satisfy t_{j-R} - t_j = u1,
t_{j+S} - t_j = u2 (mod 1).  Put d = gcd(R, S), R = d*R',
S = d*S'.  Offset consistency forces d | m; with K = m/d, the
quantities X = S'*u1 and Y = R'*u2 are the two roots of
    X + Y = K,    X*Y = 3*d^2*(R'*S')^2/4.
Counting the resulting data for fixed m: the cases R' = 0 and
S' = 0 give 2 solutions for each divisor d of m.  For R' >= 1 and
S' != 0 with gcd(R', |S'|) = 1, solutions exist exactly when
R'*|S'| <= m/(sqrt(3)*d^2), and then there are 4 (two signs of S'
and two roots).  This counts every tiling once, except for the
aligned tilings coming from the ordinary triangular lattice, which
have strips in all three directions and are counted three times.
For m = 2k the number A(m) of aligned tilings equals the number of
divisors of sqrt(-3)*k in the Eisenstein integers up to units
(the two rectangle sides are perpendicular Eisenstein integers of
determinant m, and multiplication by sqrt(-3) is rotation through
a right angle with scaling sqrt(3)); A(m) = 0 for odd m.  Writing
A(2k) = 2*g0(k), g0 is multiplicative with g0(p^e) = (e+1)^2 for
p = 1 (mod 3) and g0(p^e) = e+1 otherwise.  Thus
    F(2m) = sum_{d|m} [2 + 4*C(floor(m/(sqrt(3)*d^2)))] - 2*A(m),
where C(X) counts coprime pairs (R', t), R', t >= 1, R'*t <= X.

Summing over m <= M = N/2, the divisor term gives twice the divisor
summatory function.  In the coprime-pair term write m = d*k and
p = R'*t; exactly 2^omega(p) coprime pairs have product p, and k
ranges over ceil(sqrt(3)*d*p) <= k <= M/d.  An embedded C helper
sieves omega and g0 up to M/sqrt(3) by a linear sieve, evaluates
the resulting double sum (with ceil(sqrt(3)*d*p) computed by
fixed-point arithmetic), and subtracts 4*sum_{k<=M/2} g0(k).

Answer: 613979935
"""

import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef long long ll;
static const ll MOD = 1000000007LL;

static ll isqrt128(__int128 x) {
    ll r = (ll)sqrtl((long double)x);
    while ((__int128)(r + 1) * (r + 1) <= x) r++;
    while ((__int128)r * r > x) r--;
    return r;
}

int main(int argc, char **argv) {
    ll N = atoll(argv[1]);
    ll M = N / 2;
    ll K = M / 2;
    ll Pmax = isqrt128((__int128)M * M / 3); /* floor(M/sqrt(3)) */

    uint8_t *omega = malloc(Pmax + 1);
    uint8_t *expnt = malloc(Pmax + 1);
    uint8_t *comp = calloc(Pmax + 1, 1);
    uint16_t *g0 = malloc((Pmax + 1) * sizeof(uint16_t));
    uint32_t *primes = malloc((Pmax / 10 + 100000) * sizeof(uint32_t));
    if (!omega || !expnt || !comp || !g0 || !primes) return 1;
    omega[0] = omega[1] = 0;
    expnt[0] = expnt[1] = 0;
    g0[0] = 0;
    g0[1] = 1;
    ll pc = 0;
    for (ll i = 2; i <= Pmax; i++) {
        if (!comp[i]) {
            primes[pc++] = (uint32_t)i;
            omega[i] = 1;
            expnt[i] = 1;
            g0[i] = (i % 3 == 1 ? 4 : 2);
        }
        for (ll j = 0; j < pc; j++) {
            ll p = primes[j];
            if (i > Pmax / p) break;
            ll n = i * p;
            comp[n] = 1;
            if (i % p == 0) {
                int e = expnt[i];
                expnt[n] = e + 1;
                omega[n] = omega[i];
                if (p % 3 == 1)
                    g0[n] = g0[i] / ((e + 1) * (e + 1)) * (e + 2) * (e + 2);
                else
                    g0[n] = g0[i] / (e + 1) * (e + 2);
                break;
            } else {
                expnt[n] = 1;
                omega[n] = omega[i] + 1;
                g0[n] = g0[i] * g0[p];
            }
        }
    }
    free(comp);
    free(expnt);
    free(primes);

    __int128 sum_g0 = 0;
    for (ll i = 1; i <= K; i++) sum_g0 += g0[i];
    free(g0);

    /* Divisor summatory D(M) = sum_{d<=M} floor(M/d), grouped. */
    __int128 D = 0;
    for (ll l = 1; l <= M;) {
        ll q = M / l;
        ll r = M / q;
        D += (__int128)q * (r - l + 1);
        l = r + 1;
    }

    /* S = sum_{s,p} 2^omega(p) * (floor(M/s) - ceil(sqrt(3)*s*p) + 1)_+
       ceil(A*sqrt(3)) is evaluated with A*sqrt(3) in fixed point
       with 62 fractional bits; the error (< 1e-10) is far below the
       distance from A*sqrt(3) to the nearest integer. */
    const unsigned __int128 SQRT3_62 =
        (unsigned __int128)7987674492471257550ULL; /* floor(sqrt(3)*2^62) */
    __int128 S = 0;
    for (ll s = 1;; s++) {
        ll L = M / s;
        ll pmax = (ll)((long double)L / (sqrtl(3.0L) * s));
        while (3 * (__int128)s * s * (pmax + 1) * (pmax + 1) <= (__int128)L * L)
            pmax++;
        while (pmax > 0 && 3 * (__int128)s * s * pmax * pmax > (__int128)L * L)
            pmax--;
        if (pmax < 1) break;
        unsigned __int128 acc = 0;
        unsigned __int128 inc = (unsigned __int128)s * SQRT3_62;
        for (ll p = 1; p <= pmax; p++) {
            acc += inc;
            ll ceil_val = (ll)(acc >> 62) + 1;
            ll term = L - ceil_val + 1;
            if (term > 0) S += (__int128)(1 << omega[p]) * term;
        }
    }
    free(omega);

    __int128 G = 2 * D + 4 * S - 4 * sum_g0;
    ll ans = (ll)(G % MOD);
    if (ans < 0) ans += MOD;
    printf("%lld\n", ans);
    return 0;
}
"""


def G(N: int) -> int:
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "toriangulations.c")
        exe = os.path.join(td, "toriangulations")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run(
            [exe, str(N)], capture_output=True, text=True, check=True
        )
        return int(out.stdout.strip())


def solve() -> int:
    ans = G(10**9)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
