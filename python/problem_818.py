"""Project Euler 818: fourth moment of the number of SETs in a 12-card hand.
https://projecteuler.net/problem=818

Approach: cards are points of F_3^4 and SETs are its 1080 affine lines.
Expanding the fourth power over ordered quadruples of lines gives
F(n) = sum_m N_m C(81 - m, n - m), where N_m counts ordered line
quadruples whose union has m cards.  Fixing the first line, the second
is of four symmetry types (same, intersecting, parallel, skew) with
known orbit sizes; an embedded C helper enumerates the third and fourth
lines over 81-bit masks for one representative of each type.

Answer: 11871909492066000
"""
import math
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
int main(void) {
    int pts[81][4], idx = 0;
    int index[3][3][3][3];
    for (int x = 0; x < 3; x++) for (int y = 0; y < 3; y++)
    for (int z = 0; z < 3; z++) for (int w = 0; w < 3; w++) {
        index[x][y][z][w] = idx;
        pts[idx][0] = x; pts[idx][1] = y; pts[idx][2] = z; pts[idx][3] = w;
        idx++;
    }
    u128 masks[1080]; int nm = 0;
    for (int i = 0; i < 81; i++) for (int j = 0; j < 81; j++) {
        int d[4], nonzero = 0;
        for (int t = 0; t < 4; t++) {
            d[t] = (pts[j][t] - pts[i][t] + 3) % 3;
            if (d[t]) nonzero = 1;
        }
        if (!nonzero) continue;
        u128 mask = 0;
        for (int t = 0; t < 3; t++) {
            int c[4];
            for (int s = 0; s < 4; s++) c[s] = (pts[i][s] + t * d[s]) % 3;
            mask |= (u128)1 << index[c[0]][c[1]][c[2]][c[3]];
        }
        int seen = 0;
        for (int t = 0; t < nm; t++) if (masks[t] == mask) { seen = 1; break; }
        if (!seen) masks[nm++] = mask;
    }
    /* representatives with first line {(t,0,0,0)} */
    u128 l1 = 0, reps[4];
    for (int t = 0; t < 3; t++) l1 |= (u128)1 << index[t][0][0][0];
    reps[0] = l1;
    reps[1] = 0; for (int t = 0; t < 3; t++) reps[1] |= (u128)1 << index[0][t][0][0];
    reps[2] = 0; for (int t = 0; t < 3; t++) reps[2] |= (u128)1 << index[t][1][0][0];
    reps[3] = 0; for (int t = 0; t < 3; t++) reps[3] |= (u128)1 << index[0][1][t][0];
    long long weights[4] = {1080LL, 1080LL * 117, 1080LL * 26, 1080LL * 936};
    long long Nm[13] = {0};
    for (int r = 0; r < 4; r++) {
        u128 base = l1 | reps[r];
        for (int i = 0; i < nm; i++) {
            u128 b3 = base | masks[i];
            for (int j = 0; j < nm; j++) {
                u128 u = b3 | masks[j];
                int cnt = __builtin_popcountll((unsigned long long)u)
                        + __builtin_popcountll((unsigned long long)(u >> 64));
                Nm[cnt] += weights[r];
            }
        }
    }
    for (int m = 0; m < 13; m++) printf("%lld\n", Nm[m]);
    return 0;
}
"""


def solve(n=12):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout
    nm = [int(x) for x in out.split()]
    ans = sum(nm[m] * math.comb(81 - m, n - m) for m in range(13) if n >= m)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
