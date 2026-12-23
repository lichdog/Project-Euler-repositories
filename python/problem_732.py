"""Standing on the Shoulders of Trolls.

Maximise the total IQ of trolls who can escape from a hole whose depth is
(sum of heights)/sqrt(2), for 1000 trolls with generated parameters.

Approach: if trolls escape in some order, troll i can escape exactly when
the total height of those who escaped before it is at most
H(1-1/sqrt(2)) + l_i, where l_i is its arm length: the remaining stack
plus its own height and arm must reach the surface.  This is scheduling
with processing times h_i, deadlines C + l_i + h_i for the cumulative
height including i, and profits q_i.  Sorting by deadline and knapsack
DP over total escaped height gives the optimum.  It reproduces
Q(5)=401 and Q(15)=941.

Answer: 45609
https://projecteuler.net/problem=732
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct { int h, l, q; } Troll;
static int cmp(const void *a, const void *b) {
    const Troll *x = a, *y = b;
    return (x->l + x->h) - (y->l + y->h);
}
static int solve_n(int N) {
    int *r = malloc(sizeof(int) * 3 * N);
    long long v = 1;
    for (int i = 0; i < 3 * N; i++) { r[i] = (int)(v % 101) + 50; v = v * 5 % 1000000007LL; }
    Troll *t = malloc(sizeof(Troll) * N);
    long long H = 0;
    for (int i = 0; i < N; i++) {
        t[i].h = r[3*i]; t[i].l = r[3*i+1]; t[i].q = r[3*i+2];
        H += t[i].h;
    }
    long double C = (long double)H * (1.0L - 1.0L / sqrtl(2.0L));
    qsort(t, N, sizeof(Troll), cmp);
    int maxh = (int)C + 400;
    int *dp = malloc(sizeof(int) * (maxh + 1));
    for (int i = 0; i <= maxh; i++) dp[i] = -1000000000;
    dp[0] = 0;
    int cur = 0;
    for (int i = 0; i < N; i++) {
        int lim = (int)(C + t[i].l + t[i].h);
        int up = cur < lim - t[i].h ? cur : lim - t[i].h;
        for (int s = up; s >= 0; s--)
            if (dp[s] >= 0 && dp[s] + t[i].q > dp[s + t[i].h])
                dp[s + t[i].h] = dp[s] + t[i].q;
        cur += t[i].h; if (cur > maxh) cur = maxh;
    }
    int best = 0;
    for (int i = 0; i <= maxh; i++) if (dp[i] > best) best = dp[i];
    free(r); free(t); free(dp);
    return best;
}
int main(void) {
    if (solve_n(5) != 401 || solve_n(15) != 941) return 1;
    printf("%d\n", solve_n(1000));
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", src, "-o", exe, "-lm"],
                       check=True)
        out = subprocess.check_output([exe], text=True).strip()
    ans = int(out)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
