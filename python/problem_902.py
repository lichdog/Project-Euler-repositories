"""Problem 902: Sum of lexicographic ranks of powers of a specific permutation with cycle lengths 1..m, for m=100.
Approach: Rank-1 is a weighted inversion count over position pairs. For a pair in cycles of lengths a and b, counting powers k modulo lcm(a,b) reduces to comparing cycle elements with a phase congruence modulo gcd(a,b); summing over ordered cycle pairs is done by an embedded C loop.
Answer: 343557869
Link: https://projecteuler.net/problem=902
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static const int64_t MOD = 1000000007LL;
static int64_t modpow(int64_t a, int64_t e) {
    int64_t r = 1;
    while (e) {
        if (e & 1) r = r * a % MOD;
        a = a * a % MOD;
        e >>= 1;
    }
    return r;
}
static int igcd(int a, int b) { return b ? igcd(b, a % b) : a; }
int main(int argc, char **argv) {
    int m = argc > 1 ? atoi(argv[1]) : 100;
    int n = m * (m + 1) / 2;
    int *sigma = malloc((n + 1) * sizeof(int));
    int *tau = malloc((n + 1) * sizeof(int));
    int *tauinv = malloc((n + 1) * sizeof(int));
    int *pi = malloc((n + 1) * sizeof(int));
    for (int k = 1; k <= m; k++) {
        int start = k * (k - 1) / 2 + 1;
        int end = k * (k + 1) / 2;
        for (int i = start; i <= end; i++) sigma[i] = (i == end ? start : i + 1);
    }
    for (int i = 1; i <= n; i++) tau[i] = (int)(((1000000007LL * i) % n) + 1);
    for (int i = 1; i <= n; i++) tauinv[tau[i]] = i;
    for (int i = 1; i <= n; i++) pi[i] = tauinv[sigma[tau[i]]];
    /* cycles */
    int *seen = calloc(n + 1, sizeof(int));
    int *cyc_start = malloc((m + 1) * sizeof(int));
    int *cyc_len = malloc((m + 1) * sizeof(int));
    int *members = malloc(n * sizeof(int));
    int *pos = malloc((n + 1) * sizeof(int));
    int ncyc = 0, fill = 0;
    for (int i = 1; i <= n; i++) if (!seen[i]) {
        cyc_start[ncyc] = fill;
        int len = 0, x = i;
        while (!seen[x]) {
            seen[x] = 1;
            pos[x] = len;
            members[fill++] = x;
            len++;
            x = pi[x];
        }
        cyc_len[ncyc] = len;
        ncyc++;
    }
    int64_t *fact = malloc((n + 1) * sizeof(int64_t));
    fact[0] = 1;
    for (int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % MOD;
    int64_t mfact = fact[m];
    int64_t total = mfact;
    int64_t *cnt = malloc((m + 1) * sizeof(int64_t));
    int64_t *S = malloc((m + 1) * sizeof(int64_t));
    for (int ca = 0; ca < ncyc; ca++) {
        int a = cyc_len[ca];
        int *A = members + cyc_start[ca];
        for (int cb = 0; cb < ncyc; cb++) {
            int b = cyc_len[cb];
            int *B = members + cyc_start[cb];
            if (ca == cb) {
                for (int d = 0; d < a; d++) {
                    int64_t c = 0;
                    for (int i = 0; i < a; i++) if (A[i] > A[(i + d) % a]) c++;
                    cnt[d] = c;
                }
                int64_t s = 0;
                for (int i = 0; i < a; i++) {
                    int j = A[i];
                    int64_t w = fact[n - j];
                    for (int t_i = 0; t_i < a; t_i++) {
                        int t = A[t_i];
                        if (j < t) {
                            int d = (t_i - i) % a; if (d < 0) d += a;
                            s = (s + w * cnt[d]) % MOD;
                        }
                    }
                }
                int64_t factor = mfact * modpow(a, MOD - 2) % MOD;
                total = (total + factor * s) % MOD;
            } else {
                int g = igcd(a, b);
                int l = a / g * b;
                for (int d = 0; d < g; d++) { cnt[d] = 0; S[d] = 0; }
                for (int i = 0; i < a; i++)
                    for (int j = 0; j < b; j++)
                        if (A[i] > B[j]) {
                            int d = (i - j) % g; if (d < 0) d += g;
                            cnt[d]++;
                        }
                for (int i = 0; i < a; i++) {
                    int j = A[i];
                    int64_t w = fact[n - j];
                    for (int t_i = 0; t_i < b; t_i++) {
                        int t = B[t_i];
                        if (j < t) {
                            int d = (i - t_i) % g; if (d < 0) d += g;
                            S[d] += w; if (S[d] >= (1LL << 62)) S[d] %= MOD;
                        }
                    }
                }
                int64_t s = 0;
                for (int d = 0; d < g; d++) s = (s + cnt[d] % MOD * (S[d] % MOD)) % MOD;
                int64_t factor = mfact * modpow(l, MOD - 2) % MOD;
                total = (total + factor * s) % MOD;
            }
        }
    }
    printf("%lld\n", (long long)total);
    return 0;
}
"""


def solve(m=100):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "p902.c")
        exe = os.path.join(td, "p902")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe, str(m)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())
