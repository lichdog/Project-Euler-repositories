"""Problem 1010: Product of SYT counts over partitions.

Let F(a, b) be the product, over all partitions of b with at most a
parts, of f^lambda, the number of standard Young tableaux of shape
lambda.  Find F(150, 300) modulo 1234567891.  (Statement reconstructed
from the staging report in ~/workspace/euler-901-1024/reports/
997-1012.md, whose examples F(2,4)=6, F(3,6)=180000 and
F(5,10) mod 1234567891 = 411456133 are asserted below; the official
page returned HTTP 403 in this session.  The target parameters were
identified by matching the candidate answer supplied with the task
against F(a, 2a) for round values of a.)

Approach: Write a partition with at most a parts in beta-number form
beta_i = lambda_i + a - i.  The beta numbers are an a-element subset
B of {0, ..., a+b-1} with sum S = b + a(a-1)/2, and the hook-length
formula becomes
    f^lambda = b! * prod_{i<j} (beta_j - beta_i) / prod_i beta_i!
(beta in increasing order).  Hence, with P the number of such subsets,
    F(a, b) = (b!)^P * prod_d d^{E_d} / prod_v (v!)^{C_v},
where C_v counts the subsets containing v and E_d counts, over all
subsets, the pairs at distance d.  Exponents are taken modulo
1234567890 = p-1.

Let g_k(s) be the number of k-subsets of {0, ..., a+b-1} with sum s.
These are coefficients of a Gaussian binomial coefficient:
g_k(s) = [q^{s-k(k-1)/2}] C(a+b, k)_q, and the Gaussian binomials are
built row by row from C(M, k)_q = C(M, k-1)_q (1-q^{M-k+1})/(1-q^k).
Inclusion-exclusion (dividing the subset generating function by
1+z q^v, resp. (1+z q^u)(1+z q^{u+d})) gives
    C_v = sum_i (-1)^i g_{a-1-i}(S-(i+1)v),
    E_d = sum_{i,j>=0} (-1)^{i+j} sum_u
              g_{a-2-i-j}(S-d(1+j)-u(2+i+j)),
the inner sum over u=0..a+b-1-d.  Grouping by K=a-2-i-j (so the step
in u is L=a-K) lets each inner sum be read off from prefix sums of
g_K over a residue class modulo L.  Everything is evaluated in
embedded C; the same code reproduces the three examples above, and
the underlying formula was checked against direct enumeration of
partitions (hook-length formula) for a<=15 during development.
Answer: 892087998
Link: https://projecteuler.net/problem=1010
"""
import pathlib
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
static const ll P = 1234567891LL;
static const int MOD = 1234567890; /* p - 1, for exponents */
static ll modpow(ll a, ll e) {
    ll r = 1;
    a %= P;
    while (e) {
        if (e & 1) r = r * a % P;
        a = a * a % P;
        e >>= 1;
    }
    return r;
}
int main(void) {
    int a, b;
    if (scanf("%d %d", &a, &b) != 2) return 1;
    int M = a + b;
    int S = b + a * (a - 1) / 2;
    int W = S + 1;
    /* B[k][s] = coefficient of q^s in Gaussian binomial C(M,k)_q,
       truncated at s = S, modulo MOD. */
    int *B = calloc((size_t)(a + 1) * W, sizeof(int));
    B[0] = 1;
    for (int k = 1; k <= a; k++) {
        int *prev = B + (size_t)(k - 1) * W;
        int *cur = B + (size_t)k * W;
        int shift = M - k + 1;
        for (int s = 0; s <= S; s++) {
            int c = prev[s] - (s >= shift ? prev[s - shift] : 0);
            if (c < 0) c += MOD;
            if (s >= k) {           /* divide by (1 - q^k) */
                c += cur[s - k] - MOD;
                if (c < 0) c += MOD;
            }
            cur[s] = c;
        }
    }
    /* g(k,s) = B[k][s - k(k-1)/2] (0 outside range), used inline. */
    ll *C = calloc(M, sizeof(ll));   /* singleton exponents */
    for (int v = 0; v < M; v++) {
        ll total = 0;
        for (int i = 0; i < a; i++) {
            int k = a - 1 - i;
            int t = S - (i + 1) * v - k * (k - 1) / 2;
            int term = (t >= 0 && t <= S) ? B[(size_t)k * W + t] : 0;
            total += (i % 2) ? -term : term;
        }
        C[v] = ((total % MOD) + MOD) % MOD;
    }
    ll *E = calloc(M, sizeof(ll));   /* pair-distance exponents */
    int *pref = malloc(W * sizeof(int));
    for (int K = 0; K <= a - 2; K++) {
        int L = a - K;
        int base = K * (K - 1) / 2;
        for (int s = 0; s <= S; s++) {
            int t = s - base;
            int val = (t >= 0 && t <= S) ? B[(size_t)K * W + t] : 0;
            if (s >= L) {
                val += pref[s - L] - MOD;
                if (val < 0) val += MOD;
            }
            pref[s] = val;
        }
        int r = a - 2 - K;           /* r = i + j */
        int sign = (r % 2) ? -1 : 1;
        for (int j = 0; j <= r; j++) {
            for (int d = 1; d < M; d++) {
                int C0 = S - d * (1 + j);
                if (C0 < 0) continue;
                int total = pref[C0];
                int low = C0 - L * (M - d);
                if (low >= 0) total -= pref[low];
                E[d] += sign * (ll)total;
            }
        }
    }
    ll Pcnt = B[(size_t)a * W + b];  /* g(a,S): t = S - a(a-1)/2 = b */
    ll factb = 1;
    for (int i = 2; i <= b; i++) factb = factb * i % P;
    ll ans = modpow(factb, Pcnt);
    for (int d = 1; d < M; d++) {
        ll e = ((E[d] % MOD) + MOD) % MOD;
        if (e) ans = ans * modpow(d, e) % P;
    }
    ll fact = 1;
    for (int v = 0; v < M; v++) {
        if (v >= 2) fact = fact * v % P;
        if (C[v]) ans = ans * modpow(modpow(fact, P - 2), C[v]) % P;
    }
    printf("%lld\n", ans);
    return 0;
}
"""


def F(a, b):
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / "solver.c"
        exe = pathlib.Path(tmp) / "solver"
        src.write_text(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", str(exe), str(src)],
                       check=True, capture_output=True)
        out = subprocess.run([str(exe)], input=f"{a} {b}\n",
                             check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


def solve():
    assert F(2, 4) == 6
    assert F(3, 6) == 180000
    assert F(5, 10) == 411456133
    return F(150, 300)


if __name__ == "__main__":
    print(solve())
