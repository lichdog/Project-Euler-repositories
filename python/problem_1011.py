"""Problem 1011: Modified Euclidean Algorithm; find E(3000000).
Approach: f is symmetric.  For an off-diagonal pair with smaller entry x
and larger entry y, one step replaces y by q=floor(y/x), so f(x,y)=f(x,q)
with x*q<N.  Hence only pairs (u,v), u<=v, u*v<N, are ever needed after
the first step (about 24 million for N=3000000); they are tabulated in
order of increasing v, since the next pair (u,floor(v/u)) has smaller
maximum.  The sum over all ordered pairs groups y by q=floor(y/x) for
each x (interval counts), doubles for the two orders, and adds the
diagonal sum.  The embedded C checks E(10)=343 and E(100)=269288.
Answer: 6750031298491815420
Link: https://projecteuler.net/problem=1011
"""
import pathlib
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long solve_E(int N) {
    int lim = N - 1;
    int U = 1;
    while ((long long)(U + 1) * (U + 1) < N) U++;
    /* offsets[u] for u=1..U: entries v=u..floor(lim/u) */
    size_t *off = malloc((U + 2) * sizeof(size_t));
    size_t total_entries = 0;
    for (int u = 1; u <= U; u++) {
        off[u] = total_entries;
        int vmax = lim / u;
        if (vmax >= u) total_entries += (size_t)(vmax - u + 1);
    }
    int *g = malloc(total_entries * sizeof(int));
    if (!g || !off) exit(1);
    for (int v = 1; v <= lim; v++) {
        int umax = lim / v;
        if (umax > v) umax = v;
        if (umax > U) umax = U;
        for (int u = 1; u <= umax; u++) {
            int val;
            if (u == 1 || u == v) {
                val = v;
            } else {
                int q = v / u;
                int a = u < q ? u : q;
                int b = u < q ? q : u;
                val = g[off[a] + (b - a)];
            }
            g[off[u] + (v - u)] = val;
        }
    }
    long long total = (long long)lim * N / 2; /* diagonal f(a,a)=a */
    for (int x = 1; x <= lim; x++) {
        int qmax = lim / x;
        for (int q = 1; q <= qmax; q++) {
            long long ylo = (long long)q * x;
            if (ylo < x + 1) ylo = x + 1;
            long long yhi = (long long)(q + 1) * x - 1;
            if (yhi > lim) yhi = lim;
            if (yhi < ylo) continue;
            int a = x < q ? x : q;
            int b = x < q ? q : x;
            int gv = g[off[a] + (b - a)];
            total += 2 * (yhi - ylo + 1) * (long long)gv;
        }
    }
    free(g);
    free(off);
    return total;
}

int main(void) {
    if (solve_E(10) != 343) return 2;
    if (solve_E(100) != 269288) return 3;
    printf("%lld\n", solve_E(3000000));
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = pathlib.Path(td) / "sol.c"
        exe = pathlib.Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.check_output([str(exe)])
    return int(out)


if __name__ == "__main__":
    print(solve())
