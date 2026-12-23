"""Secret Santa.

Failure probability when 100 people each draw two slips (never their own
name) from a hat containing two slips per person.

Approach: by symmetry the state is (c0,c1,c2), the numbers of remaining
people with 0, 1 or 2 copies of their own name still in the hat; the
number of irrelevant slips is then forced to be 2*c0+c1.  Enumerating the
current person's type and the two slips they draw gives transitions to
smaller states; memoised recursion in long double evaluates q(100).
It reproduces q(3) and q(5) to ten decimal places.

Answer: 0.0189581208
https://projecteuler.net/problem=740
"""

import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <string.h>
static long double memo[101][101][101];
static char seen[101][101][101];
static long double dp(int c0, int c1, int c2) {
    if (seen[c0][c1][c2]) return memo[c0][c1][c2];
    seen[c0][c1][c2] = 1;
    int m = c0 + c1 + c2;
    long double res;
    if (m == 1) {
        res = c0 ? 0.0L : 1.0L;
    } else {
        res = 0.0L;
        int counts[3] = {c0, c1, c2};
        for (int t = 0; t < 3; t++) if (counts[t]) {
            int a[3] = {c0, c1, c2}; a[t]--;
            int a0 = a[0], a1 = a[1], a2 = a[2];
            int I = 2*c0 + c1, A = a1, B = 2*a2, D = I + A + B;
            long long denom = (long long)D * (D - 1) / 2;
            struct { long long cnt; int x, y, z; } out[7] = {
                {(long long)I*(I-1)/2, a0, a1, a2},
                {(long long)I*A, a0+1, a1-1, a2},
                {(long long)I*B, a0, a1+1, a2-1},
                {(long long)A*(A-1)/2, a0+2, a1-2, a2},
                {(long long)A*B, a0+1, a1, a2-1},
                {a2, a0+1, a1, a2-1},
                {(long long)a2*(a2-1)/2*4, a0, a1+2, a2-2}
            };
            long double s = 0.0L;
            for (int i = 0; i < 7; i++)
                if (out[i].cnt > 0) s += (long double)out[i].cnt * dp(out[i].x, out[i].y, out[i].z);
            res += (long double)counts[t] / m * s / (long double)denom;
        }
    }
    memo[c0][c1][c2] = res;
    return res;
}
int main(void) {
    memset(seen, 0, sizeof(seen));
    long double q3 = dp(0, 0, 3);
    memset(seen, 0, sizeof(seen));
    long double q5 = dp(0, 0, 5);
    if (q3 < 0.36111111105L || q3 > 0.36111111115L) return 1;
    if (q5 < 0.24760959935L || q5 > 0.24760959945L) return 1;
    memset(seen, 0, sizeof(seen));
    printf("%.15Lf\n", dp(0, 0, 100));
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-std=c11", src, "-o", exe],
                       check=True)
        out = subprocess.check_output([exe], text=True).strip()
    ans = f"{float(out):.10f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
