"""Problem 677: Unlabelled coloured trees with degree caps and no yellow-yellow edge, g(10000) modulo 1e9+7.
https://projecteuler.net/problem=677
Approach: Rooted trees by root colour satisfy multiset equations (cycle-index formulas for up to 4 children); Otter's dissimilarity relation turns node-rooted counts into unlabelled counts. The O(n^2) convolutions run in an embedded C helper because pure Python is too slow at n=10000.
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MOD 1000000007LL
typedef long long ll;
static ll *AR, *AB, *AY, *SALL, *SNOY, *P2A, *P3A, *SS2A, *P2N;
static int N;

/* sum_i a[i] * b[m-i] (mod MOD); terms are < MOD^2 and there are <= 10001
   of them, so a __int128 accumulator cannot overflow. */
static ll conv_at(const ll *a, const ll *b, int m) {
    __int128 acc = 0;
    for (int i = 0; i <= m; i++) acc += (__int128)a[i] * b[m - i];
    return (ll)(acc % MOD);
}
/* sum_i a[i] * s[(m-i)/d] over i with d | (m-i); the d-th Pólya substitution */
static ll conv_sub_at(const ll *a, const ll *s, int m, int d) {
    __int128 acc = 0;
    for (int t = 0; t <= m; t += d) acc += (__int128)a[m - t] * s[t / d];
    return (ll)(acc % MOD);
}

int main(int argc, char **argv) {
    N = atoi(argv[1]);
    AR = calloc(N + 1, sizeof(ll)); AB = calloc(N + 1, sizeof(ll));
    AY = calloc(N + 1, sizeof(ll)); SALL = calloc(N + 1, sizeof(ll));
    SNOY = calloc(N + 1, sizeof(ll)); P2A = calloc(N + 1, sizeof(ll));
    P3A = calloc(N + 1, sizeof(ll)); SS2A = calloc(N + 1, sizeof(ll));
    P2N = calloc(N + 1, sizeof(ll));
    const ll inv2 = 500000004LL, inv6 = 166666668LL, inv24 = 41666667LL;

    /* A_c[n]: rooted trees whose root has colour c and one parent edge, so
       the root may have at most cap(c)-1 children (red 3, blue/yellow 2).
       Children of a red or blue root form a multiset drawn from SALL =
       AR+AB+AY; children of a yellow root from SNOY = AR+AB (no yellow
       child).  Multisets of size 2 and 3 use the cycle index of S_2, S_3. */
    for (int n = 1; n <= N; n++) {
        int m = n - 1;  /* total size of the children */
        P2A[m] = conv_at(SALL, SALL, m);
        P3A[m] = conv_at(P2A, SALL, m);
        SS2A[m] = conv_sub_at(SALL, SALL, m, 2);
        P2N[m] = conv_at(SNOY, SNOY, m);

        ll ma0 = (m == 0), ma1 = SALL[m];
        ll ma2 = (P2A[m] + (m % 2 == 0 ? SALL[m / 2] : 0)) % MOD * inv2 % MOD;
        ll ma3 = (P3A[m] + 3 * SS2A[m] + 2 * (m % 3 == 0 ? SALL[m / 3] : 0)) % MOD
                 * inv6 % MOD;
        ll mn0 = (m == 0), mn1 = SNOY[m];
        ll mn2 = (P2N[m] + (m % 2 == 0 ? SNOY[m / 2] : 0)) % MOD * inv2 % MOD;

        AR[n] = (ma0 + ma1 + ma2 + ma3) % MOD;
        AB[n] = (ma0 + ma1 + ma2) % MOD;
        AY[n] = (mn0 + mn1 + mn2) % MOD;
        SALL[n] = (AR[n] + AB[n] + AY[n]) % MOD;
        SNOY[n] = (AR[n] + AB[n]) % MOD;
    }

    /* Node-rooted trees: root has no parent, so caps are red 4, others 3. */
    int m = N - 1;
    ll ma0 = (m == 0), ma1 = SALL[m];
    ll ma2 = (P2A[m] + (m % 2 == 0 ? SALL[m / 2] : 0)) % MOD * inv2 % MOD;
    ll ma3 = (P3A[m] + 3 * SS2A[m] + 2 * (m % 3 == 0 ? SALL[m / 3] : 0)) % MOD
             * inv6 % MOD;
    /* size-4 multisets: cycle index of S_4 */
    ll p4 = conv_at(P3A, SALL, m);
    ll p2s2 = conv_sub_at(P2A, SALL, m, 2);
    ll s2s2 = 0;
    if (m % 2 == 0) {  /* S(x^2)^2 coefficient */
        __int128 acc = 0;
        for (int i = 0; i <= m / 2; i++) acc += (__int128)SALL[i] * SALL[m / 2 - i];
        s2s2 = (ll)(acc % MOD);
    }
    ll ss3 = conv_sub_at(SALL, SALL, m, 3);
    ll ma4 = (p4 + 6 * p2s2 + 3 * s2s2 + 8 * ss3
              + 6 * (m % 4 == 0 ? SALL[m / 4] : 0)) % MOD * inv24 % MOD;

    ll mn0 = (m == 0), mn1 = SNOY[m];
    ll mn2 = (P2N[m] + (m % 2 == 0 ? SNOY[m / 2] : 0)) % MOD * inv2 % MOD;
    ll p3n = conv_at(P2N, SNOY, m);
    ll ss2n = conv_sub_at(SNOY, SNOY, m, 2);
    ll mn3 = (p3n + 3 * ss2n + 2 * (m % 3 == 0 ? SNOY[m / 3] : 0)) % MOD
             * inv6 % MOD;

    ll node_rooted = (ma0 + ma1 + ma2 + ma3 + ma4   /* red root, <=4 children */
                      + ma0 + ma1 + ma2 + ma3        /* blue root, <=3 */
                      + mn0 + mn1 + mn2 + mn3) % MOD; /* yellow root, <=3 */

    /* Otter: unlabelled = node-rooted - (ordered pairs of parent-rooted
       trees joined by an edge, minus the symmetric pairs) / 2.  Yellow-
       yellow joins are excluded from the ordered pairs, and a symmetric
       pair is only allowed when its root colour is not yellow. */
    ll pairs_all = conv_at(SALL, SALL, N);
    ll pairs_yy = conv_at(AY, AY, N);
    ll symmetric = (N % 2 == 0) ? SNOY[N / 2] : 0;
    ll edge_term = (pairs_all - pairs_yy - symmetric) % MOD * inv2 % MOD;
    ll g = (node_rooted - edge_term) % MOD;
    if (g < 0) g += MOD;
    printf("%lld\n", g);
    return 0;
}
"""


def solve(n=10000):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as fh:
            fh.write(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe, str(n)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())
