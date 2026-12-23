"""Possible final score multisets in a double round-robin tournament.

https://projecteuler.net/problem=849

Each pair of teams contributes 4 points in total, split arbitrarily, so
sorted scores s_1 <= ... <= s_n have total 2n(n-1), each at most 4(n-1),
and satisfy the generalised Landau inequalities
    s_1 + ... + s_k >= 2k(k-1)   for all k,
which are also sufficient by the usual majorisation argument for such
pairwise splits.  Counting nondecreasing sequences with these prefix
constraints is a DP over (number chosen, last value, sum), with prefix sums
over the last value for transitions; a C helper runs it for n = 100 modulo
1000000007, pruning sums that cannot reach the required total.

Answer: 936203459
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static const uint32_t MOD = 1000000007U;
int main(int argc, char **argv) {
    int n = atoi(argv[1]);
    int vmax = 4 * (n - 1);
    int total = 2 * n * (n - 1);
    int W = total + 1;
    uint32_t *dp = calloc((vmax + 1) * W, sizeof(uint32_t));
    uint32_t *ndp = calloc((vmax + 1) * W, sizeof(uint32_t));
    uint32_t *pref = malloc((vmax + 1) * W * sizeof(uint32_t));
    for (int v = 0; v <= vmax && v <= total; v++) dp[v * W + v] = 1;
    for (int i = 1; i < n; i++) {
        /* pref[w][t] = sum_{v<=w} dp[v][t] */
        for (int t = 0; t <= total; t++) {
            uint32_t run = 0;
            for (int w = 0; w <= vmax; w++) {
                run += dp[w * W + t];
                if (run >= MOD) run -= MOD;
                pref[w * W + t] = run;
            }
        }
        memset(ndp, 0, (vmax + 1) * W * sizeof(uint32_t));
        int lower_next = 2 * (i + 1) * i;
        for (int w = 0; w <= vmax; w++) {
            int t_min = 2 * i * (i - 1);
            int t_max = i * w;
            int cap = total - (n - i) * w;
            if (t_max > cap) t_max = cap;
            if (t_max > total) t_max = total;
            for (int t = t_min; t <= t_max; t++) {
                int s = t + w;
                if (s < lower_next) continue;
                if (s + (n - i - 1) * vmax < total) continue;
                ndp[w * W + s] = pref[w * W + t];
            }
        }
        uint32_t *tmp = dp; dp = ndp; ndp = tmp;
    }
    uint64_t ans = 0;
    for (int v = 0; v <= vmax; v++) ans += dp[v * W + total];
    printf("%llu\n", (unsigned long long)(ans % MOD));
    return 0;
}
"""


def f_value(n, exe):
    out = subprocess.run([exe, str(n)], capture_output=True, text=True,
                         check=True)
    return int(out.stdout.strip())


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        assert f_value(2, exe) == 3
        assert f_value(7, exe) == 32923
        ans = f_value(100, exe)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
