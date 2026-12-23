"""Project Euler 815: expected maximum number of open piles in a card process.
https://projecteuler.net/problem=815

Approach: E[max] = sum_{k>=1} Prob(max >= k).  For each threshold k an
embedded C DP over counts (c1, c2, c3) of values seen once, twice, three
times (closed and unseen values follow from the elapsed time) computes
the probability that the number of open piles ever reaches k, with
transition weights proportional to the remaining copies of each kind.

Answer: 54.12691621
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static double dp[65][65][65];
int main(void) {
    int n = 60;
    double E = 0;
    for (int k = 1; k <= n; k++) {
        memset(dp, 0, sizeof(dp));
        dp[0][0][0] = 1;
        double fail = 0;
        for (int t = 0; t < 4 * n; t++) {
            for (int c1 = 0; c1 <= n; c1++)
            for (int c2 = 0; c2 <= n - c1; c2++)
            for (int c3 = 0; c3 <= n - c1 - c2; c3++) {
                double prob = dp[c1][c2][c3];
                if (prob == 0) continue;
                int used = c1 + 2 * c2 + 3 * c3;
                if (used > t || (t - used) % 4 != 0) continue;
                int c4 = (t - used) / 4;
                int c0 = n - c1 - c2 - c3 - c4;
                if (c0 < 0) continue;
                int rem = 4 * n - t;
                int dc[4][3] = {{1,0,0},{-1,1,0},{0,-1,1},{0,0,-1}};
                int w[4] = {4 * c0, 3 * c1, 2 * c2, c3};
                for (int i = 0; i < 4; i++) if (w[i]) {
                    int nc1 = c1 + dc[i][0], nc2 = c2 + dc[i][1], nc3 = c3 + dc[i][2];
                    double np = prob * w[i] / rem;
                    if (nc1 + nc2 + nc3 >= k) fail += np;
                    else dp[nc1][nc2][nc3] += np;
                }
                dp[c1][c2][c3] = 0;
            }
        }
        E += fail;
    }
    printf("%.8f\n", E);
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
    print(out)
    return out


if __name__ == "__main__":
    solve()
