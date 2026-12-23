"""Problem 929: Compositions of 10^5 in which every run has odd length.
Approach: A run of value v has generating function R_v=x^v/(1-x^{2v}).
Summing over the last run value gives, with S=sum_v R_v/(1+R_v), the total
generating function T=S/(1-S).  Since R_v/(1+R_v)=x^v/(1+x^v-x^{2v})
=sum_k (-1)^{k+1} Fib(k) x^{vk}, the coefficients of S are divisor sums
involving Fibonacci numbers.  An embedded C helper forms S up to 10^5 and
inverts 1-S by Newton iteration, with convolutions modulo 1111124111 done
by three NTT primes and CRT.
Answer: 57322484
Link: https://projecteuler.net/problem=929
"""
import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
const ll MOD = 1111124111LL;

ll modpow(ll a, ll e, ll mod) {
    ll r = 1;
    while (e) {
        if (e & 1) r = r * a % mod;
        a = a * a % mod;
        e >>= 1;
    }
    return r;
}

void ntt(int *a, int n, int invert, int mod, int g) {
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) { int t = a[i]; a[i] = a[j]; a[j] = t; }
    }
    for (int len = 2; len <= n; len <<= 1) {
        int wlen = (int)modpow(g, (mod - 1) / len, mod);
        if (invert) wlen = (int)modpow(wlen, mod - 2, mod);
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
        ll n_inv = modpow(n, mod - 2, mod);
        for (int i = 0; i < n; i++) a[i] = (int)(a[i] * n_inv % mod);
    }
}

/* Convolution of a (na) and b (nb), coefficients in [0,MOD), truncated to
   need coefficients, returned modulo MOD.  Caller frees. */
ll *convolution(const ll *a, int na, const ll *b, int nb, int need) {
    int n = 1;
    while (n < na + nb - 1) n <<= 1;
    const int mods[3] = {998244353, 1004535809, 104857601};
    const int roots[3] = {3, 3, 3};
    int *res[3];
    for (int t = 0; t < 3; t++) {
        int mod = mods[t];
        int *fa = calloc(n, sizeof(int));
        int *fb = calloc(n, sizeof(int));
        for (int i = 0; i < na; i++) fa[i] = (int)(a[i] % mod);
        for (int i = 0; i < nb; i++) fb[i] = (int)(b[i] % mod);
        ntt(fa, n, 0, mod, roots[t]);
        ntt(fb, n, 0, mod, roots[t]);
        for (int i = 0; i < n; i++) fa[i] = (int)((ll)fa[i] * fb[i] % mod);
        ntt(fa, n, 1, mod, roots[t]);
        free(fb);
        res[t] = fa;
    }
    ll m1 = mods[0], m2 = mods[1], m3 = mods[2];
    ll inv12 = modpow(m1 % m2, m2 - 2, m2);
    ll inv123 = modpow((m1 % m3) * (m2 % m3) % m3, m3 - 2, m3);
    ll *out = malloc(need * sizeof(ll));
    for (int i = 0; i < need; i++) {
        ll r1 = res[0][i], r2 = res[1][i], r3 = res[2][i];
        ll t1 = r1;
        ll t2 = (r2 - t1) % m2; if (t2 < 0) t2 += m2;
        t2 = t2 * inv12 % m2;
        ll t3 = (r3 - t1 - (m1 % m3) * t2) % m3; if (t3 < 0) t3 += m3;
        t3 = t3 * inv123 % m3;
        __int128 x = t1 + (__int128)(m1 % MOD) * t2
                   + (__int128)((m1 % MOD) * (m2 % MOD) % MOD) * t3;
        out[i] = (ll)(x % MOD);
    }
    for (int t = 0; t < 3; t++) free(res[t]);
    return out;
}

int main(void) {
    const int N = 100000;
    ll *S = calloc(N + 1, sizeof(ll));
    ll fib_k = 1, fib_next = 1;  /* Fib(1), Fib(2) */
    for (int k = 1; k <= N; k++) {
        ll term = (k % 2 == 1) ? fib_k : (MOD - fib_k) % MOD;
        for (int multiple = k; multiple <= N; multiple += k) {
            S[multiple] += term;
            if (S[multiple] >= MOD) S[multiple] -= MOD;
        }
        ll nxt = fib_k + fib_next;
        if (nxt >= MOD) nxt -= MOD;
        fib_k = fib_next;
        fib_next = nxt;
    }
    /* A = 1 - S */
    ll *A = malloc((N + 1) * sizeof(ll));
    A[0] = 1;
    for (int i = 1; i <= N; i++) A[i] = (MOD - S[i]) % MOD;
    /* Newton inversion of A modulo x^{N+1} */
    ll *inv = malloc(sizeof(ll));
    inv[0] = 1;
    int len = 1;
    while (len <= N) {
        int next = len * 2;
        if (next > N + 1) next = N + 1;
        ll *ai = convolution(A, next, inv, len, next);
        /* B = 2 - A*inv (truncated) */
        ll *B = malloc(next * sizeof(ll));
        B[0] = (2 - ai[0] + MOD) % MOD;
        for (int i = 1; i < next; i++) B[i] = (MOD - ai[i]) % MOD;
        free(ai);
        ll *new_inv = convolution(inv, len, B, next, next);
        free(B);
        free(inv);
        inv = new_inv;
        len = next;
    }
    ll *T = convolution(S, N + 1, inv, N + 1, N + 1);
    printf("%lld\n", T[N]);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return out.stdout.strip()


if __name__ == "__main__":
    print(solve())
