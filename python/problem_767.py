"""
Project Euler 767: Window into a Matrix II
https://projecteuler.net/problem=767

Count 16 by n binary matrices in which every 2 by k window has sum
k, for k = 10^5 and n = 10^16, modulo 1,000,000,007.

Approach: write n = qk.  For two adjacent rows, the column sums
s_j are k-periodic with period sum k.  Grouping columns by their
residue modulo k, a transition between consecutive rows is, on each
residue class, either constant 1 on both rows, constant 0 on both
rows, or complementary on the two rows, with equally many classes
of the first two kinds.  Counting walks of 16 rows through this
transition, using a roots-of-unity filter for the balance condition
and separating constant from non-constant column blocks, gives
    B(k, qk) = sum_{m=0}^k C(k, m) (2^q - 2)^(k-m) A_m,
    A_m = sum_{a=0}^m C(m, a)^16.
This gives B(2, 4) = 65550 and B(3, 9) = 87273560.  Finally
A_m = (m!)^16 * (f * f)[m] where f[a] = 1/(a!)^16, so all A_m for
m <= k come from one convolution, evaluated exactly modulo
1,000,000,007 by three NTT primes and CRT in an embedded C helper.

Answer: 783976175
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef long long ll;
static const ll MOD = 1000000007LL;

static ll powmod(ll a, ll e, ll mod) {
    ll r = 1;
    a %= mod; if (a < 0) a += mod;
    while (e > 0) {
        if (e & 1) r = r * a % mod;
        a = a * a % mod;
        e >>= 1;
    }
    return r;
}

static void ntt(int *a, int n, int mod, int g, int invert) {
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) { int t = a[i]; a[i] = a[j]; a[j] = t; }
    }
    for (int len = 2; len <= n; len <<= 1) {
        int wlen = (int)powmod(g, (mod - 1) / len, mod);
        if (invert) wlen = (int)powmod(wlen, mod - 2, mod);
        for (int i = 0; i < n; i += len) {
            ll w = 1;
            for (int j = 0; j < len / 2; j++) {
                int u = a[i + j];
                int v = (int)(a[i + j + len / 2] * w % mod);
                a[i + j] = u + v < mod ? u + v : u + v - mod;
                a[i + j + len / 2] = u - v >= 0 ? u - v : u - v + mod;
                w = w * wlen % mod;
            }
        }
    }
    if (invert) {
        ll n_inv = powmod(n, mod - 2, mod);
        for (int i = 0; i < n; i++) a[i] = (int)(a[i] * n_inv % mod);
    }
}

static int *convolution_mod(const ll *f, int k, int mod, int g, int n) {
    int *fa = calloc(n, sizeof(int));
    int *fb = calloc(n, sizeof(int));
    for (int i = 0; i <= k; i++) {
        fa[i] = (int)(f[i] % mod);
        fb[i] = fa[i];
    }
    ntt(fa, n, mod, g, 0);
    ntt(fb, n, mod, g, 0);
    for (int i = 0; i < n; i++) fa[i] = (int)((ll)fa[i] * fb[i] % mod);
    ntt(fa, n, mod, g, 1);
    free(fb);
    return fa;
}

int main(int argc, char **argv) {
    int k = argc > 1 ? atoi(argv[1]) : 100000;
    ll q = argc > 2 ? atoll(argv[2]) : 100000000000LL;
    ll *fact = malloc((k + 1) * sizeof(ll));
    ll *inv_fact = malloc((k + 1) * sizeof(ll));
    ll *f = malloc((k + 1) * sizeof(ll));
    fact[0] = 1;
    for (int i = 1; i <= k; i++) fact[i] = fact[i - 1] * i % MOD;
    inv_fact[k] = powmod(fact[k], MOD - 2, MOD);
    for (int i = k; i > 0; i--) inv_fact[i - 1] = inv_fact[i] * i % MOD;
    for (int i = 0; i <= k; i++) {
        ll x = inv_fact[i];
        x = x * x % MOD; x = x * x % MOD; x = x * x % MOD; x = x * x % MOD;
        f[i] = x;
    }
    int n = 1;
    while (n < 2 * k + 1) n <<= 1;
    const int primes[3] = {998244353, 1004535809, 104857601};
    int *res[3];
    for (int i = 0; i < 3; i++) res[i] = convolution_mod(f, k, primes[i], 3, n);
    ll p1 = primes[0], p2 = primes[1], p3 = primes[2];
    ll inv12 = powmod(p1 % p2, p2 - 2, p2);
    ll inv123 = powmod((p1 % p3) * (p2 % p3) % p3, p3 - 2, p3);
    ll p1_mod = p1 % MOD;
    ll p12_mod = p1_mod * (p2 % MOD) % MOD;

    ll C = (powmod(2, q, MOD) - 2 + MOD) % MOD;
    ll inv_C = powmod(C, MOD - 2, MOD);
    ll term = powmod(C, k, MOD);
    ll total = 0;
    for (int m = 0; m <= k; m++) {
        ll r1 = res[0][m], r2 = res[1][m], r3 = res[2][m];
        ll t1 = (r2 - r1) % p2; if (t1 < 0) t1 += p2;
        t1 = t1 * inv12 % p2;
        ll t2 = (r3 - r1 - (p1 % p3) * t1) % p3; if (t2 < 0) t2 += p3;
        t2 = t2 * inv123 % p3;
        ll conv = (r1 + p1_mod * t1 + p12_mod * t2) % MOD;
        ll x = fact[m];
        x = x * x % MOD; x = x * x % MOD; x = x * x % MOD; x = x * x % MOD;
        ll A = x * conv % MOD;
        total = (total + term * A) % MOD;
        if (m < k) {
            term = term * (k - m) % MOD;
            term = term * powmod(m + 1, MOD - 2, MOD) % MOD;
            term = term * inv_C % MOD;
        }
    }
    printf("%lld\n", total);
    return 0;
}
"""


def compute(k: int, q: int) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", str(binary), str(source)], check=True)
        output = subprocess.run(
            [str(binary), str(k), str(q)],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    return int(output)


def solve() -> int:
    answer = compute(100_000, 10**11)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
