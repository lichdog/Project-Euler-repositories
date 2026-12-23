"""Project Euler 824: non-attacking sliders on a cylindrical board.
https://projecteuler.net/problem=824

Approach: Lagrange inversion on the independence polynomial of a cycle
gives L(N, K) = sum_j (-1)^(Nj) C(N, j) c(N(N-2j), K-Nj), where
c(m, k) = (m/k) C(m-k-1, k-1) for k >= 1 and c(m, 0) = 1.  For
N = 10^9, K = 10^15 there are 10^6 + 1 terms, evaluated modulo p^2 with
p = 10^7 + 19.  Binomial coefficients modulo p^2 are handled p-adically:
the valuation is the number of base-p carries, and the unit part comes
from f(n), the product of units up to n with p-factors removed
recursively.  Writing n = Qp + s, the unit product over full blocks is
((p-1)!)^Q (the harmonic correction vanishes mod p) and over the partial
block s! (1 + Qp H_s); factorials and harmonic numbers up to p are
precomputed in an embedded C helper.

Checks: the formula agrees with brute-force DP for all N<=8 and all K
(including L(2,2)=4, L(6,12)=4204761 from the statement, re-fetched:
L(10^9,10^15) mod (10^7+19)^2), and the p-adic algorithm generalised
to small primes p in {7,11,13,101,1009,10007} agrees with exact values
mod p^2 in thousands of cases.  At the actual parameters p does not
divide m=N(N-2j) (a multiple of p would be a multiple of 2p, and none
lies in range) and the valuation v below is in {0,1,2} for all j
(checked by scan; asserted in the helper).

Answer: 26532152736197
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef long long ll;
typedef __int128 i128;
static const ll P = 10000019LL;
static const ll MOD = 100000380000361LL; /* P^2 */
static ll mulmod(ll a, ll b) { return (ll)((i128)a * b % MOD); }
static ll powmod(ll a, ll e) {
    ll r = 1; a %= MOD;
    while (e) { if (e & 1) r = mulmod(r, a); a = mulmod(a, a); e >>= 1; }
    return r;
}
static ll invmod(ll a) { return powmod(a, P * (P - 1) - 1); }
static uint64_t *fact;
static uint32_t *H;
static ll wilson_w;
static ll g_func(ll n) {
    ll Q = n / P, s = n % P;
    ll pw = mulmod(mulmod(Q % P, P), wilson_w);
    ll block = (Q % 2 == 0) ? (1 - pw + MOD) % MOD : (MOD - 1 + pw) % MOD;
    ll partial = mulmod((ll)fact[s],
                        (1 + mulmod(mulmod(Q % P, P), (ll)H[s])) % MOD);
    return mulmod(block, partial);
}
static ll f_func(ll n) {
    ll r = 1;
    while (n) { r = mulmod(r, g_func(n)); n /= P; }
    return r;
}
static int vp_binom(ll A, ll B) {
    ll D = A - B;
    int carries = 0, carry = 0;
    while (B || D) {
        if (B % P + D % P + carry >= P) { carries++; carry = 1; }
        else carry = 0;
        B /= P; D /= P;
    }
    return carries;
}
int main(void) {
    fact = malloc(P * sizeof(uint64_t));
    H = malloc(P * sizeof(uint32_t));
    fact[0] = 1;
    for (ll i = 1; i < P; i++) fact[i] = mulmod((ll)fact[i - 1], i);
    uint32_t *inv = malloc(P * sizeof(uint32_t));
    inv[1] = 1;
    for (ll i = 2; i < P; i++) inv[i] = (uint32_t)(P - (P / i) * inv[P % i] % P);
    H[0] = 0;
    for (ll i = 1; i < P; i++) H[i] = (H[i - 1] + inv[i]) % (uint32_t)P;
    free(inv);
    wilson_w = ((ll)fact[P - 1] + 1) / P;
    ll N = 1000000000LL, K = 1000000000000000LL;
    ll D = N * N - 2 * K;
    ll inv_fD = invmod(f_func(D));
    ll *invj = malloc(1000002 * sizeof(ll));
    invj[1] = 1;
    for (int i = 2; i <= 1000001; i++)
        invj[i] = MOD - mulmod(MOD / i, invj[MOD % i]);
    ll binomN = 1, ans = 0;
    for (ll j = 0; j <= 1000000; j++) {
        ll term;
        if (j == 1000000) {
            term = binomN; /* k = 0, c = 1 */
        } else {
            ll m = N * (N - 2 * j), k = K - N * j;
            ll A = m - k - 1, B = k - 1;
            int v = vp_binom(A, B);
            ll kk = k;
            while (kk % P == 0) { kk /= P; v--; }
            if (v < 0 || m % P == 0) { printf("valuation error\n"); return 1; }
            if (v >= 2) {
                term = 0;
            } else {
                ll unit = mulmod(f_func(A), mulmod(invmod(f_func(B)), inv_fD));
                unit = mulmod(unit, m % MOD);
                unit = mulmod(unit, invmod(kk % MOD));
                unit = mulmod(unit, binomN);
                term = unit;
                for (int i = 0; i < v; i++) term = mulmod(term, P);
            }
        }
        ans += term;
        if (ans >= MOD) ans -= MOD;
        if (j < 1000000)
            binomN = mulmod(binomN, mulmod((N - j) % MOD, invj[j + 1]));
    }
    printf("%lld\n", ans % MOD);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout.strip()
    ans = int(out)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
