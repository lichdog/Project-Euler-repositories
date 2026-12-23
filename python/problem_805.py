"""Project Euler 805: smallest integers whose digit rotation is a cube ratio.
https://projecteuler.net/problem=805

Approach: for r = (u/v)^3 write a = u^3, b = v^3, D = 10b - a.  An
ell-digit n with leading digit d satisfying the rotation equation must
equal d*b*(10^ell - 1)/D, so D > 0 and, after removing factors 2 and 5
from D (which d must supply), ell is a multiple of the multiplicative
order of 10 modulo the remaining part divided by gcd with d.  The digit
conditions become two elementary inequalities, checked exactly for the
only small ell where they can fail.  An embedded C helper evaluates all
coprime pairs u, v <= 200 and sums the contributions modulo 10^9+7.

Answer: 119719335
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static const ll MOD = 1000000007LL;
static ll modpow(ll a, ll e, ll mod) {
    ll r = 1 % mod; a %= mod;
    while (e) { if (e & 1) r = (__int128)r * a % mod; a = (__int128)a * a % mod; e >>= 1; }
    return r;
}
static int primes[10000], np = 0;
static ll phi_of(ll n) {
    ll res = n, x = n;
    for (int i = 0; i < np && (ll)primes[i] * primes[i] <= x; i++) {
        ll p = primes[i];
        if (x % p == 0) { while (x % p == 0) x /= p; res -= res / p; }
    }
    if (x > 1) res -= res / x;
    return res;
}
static ll reduce_order(ll ord, ll m) {
    if (m == 1) return 1;
    ll x = ord;
    for (int i = 0; i < np && (ll)primes[i] * primes[i] <= x; i++) {
        ll p = primes[i];
        if (x % p == 0) {
            while (x % p == 0) x /= p;
            while (ord % p == 0 && modpow(10, ord / p, m) == 1) ord /= p;
        }
    }
    if (x > 1) while (ord % x == 0 && modpow(10, ord / x, m) == 1) ord /= x;
    return ord;
}
static ll gcdll(ll a, ll b) { while (b) { ll t = a % b; a = b; b = t; } return a; }
int main(void) {
    const int M = 200, LIM = 100000;
    char *sieve = malloc(LIM + 1);
    for (int i = 2; i <= LIM; i++) sieve[i] = 1;
    for (int i = 2; i * i <= LIM; i++) if (sieve[i])
        for (int j = i * i; j <= LIM; j += i) sieve[j] = 0;
    for (int i = 2; i <= LIM; i++) if (sieve[i]) primes[np++] = i;
    ll ans = 0;
    for (int u = 1; u <= M; u++) for (int v = 1; v <= M; v++) if (gcdll(u, v) == 1) {
        ll a = (ll)u * u * u, b = (ll)v * v * v, Delta = 10 * b - a;
        if (Delta <= 0) continue;
        ll tmp = Delta; int e2 = 0, e5 = 0;
        while (tmp % 2 == 0) { tmp /= 2; e2++; }
        while (tmp % 5 == 0) { tmp /= 5; e5++; }
        ll need = 1;
        for (int i = 0; i < e2; i++) need *= 2;
        for (int i = 0; i < e5; i++) need *= 5;
        if (need > 9) continue;
        ll ord_full = (tmp == 1) ? 1 : reduce_order(phi_of(tmp), tmp);
        ll best_ell = -1; int best_d = 0;
        for (int d = (int)need; d <= 9; d += (int)need) {
            ll ord = reduce_order(ord_full, tmp / gcdll(tmp, d));
            ll ell = ord;
            while (ell <= 7) {
                ll pow10 = 1;
                for (int i = 0; i < ell - 1; i++) pow10 *= 10;
                if (a * pow10 >= b) break;
                ell += ord;
            }
            ll coeff = (ll)(d + 1) * a - 10 * b;
            if (coeff > 0) {
                if (ell > 8) continue;
                ll pow10 = 1;
                for (int i = 0; i < ell - 1; i++) pow10 *= 10;
                if (!((__int128)pow10 * coeff < (__int128)d * b)) continue;
            }
            if (best_ell == -1 || ell < best_ell || (ell == best_ell && d < best_d)) {
                best_ell = ell; best_d = d;
            }
        }
        if (best_ell != -1) {
            ll contrib = (__int128)best_d * (b % MOD) % MOD;
            contrib = contrib * ((modpow(10, best_ell, MOD) + MOD - 1) % MOD) % MOD;
            contrib = contrib * modpow(Delta % MOD, MOD - 2, MOD) % MOD;
            ans = (ans + contrib) % MOD;
        }
    }
    printf("%lld\n", ans);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout.strip()
    ans = int(out)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
