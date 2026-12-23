"""Project Euler 823: factor shuffle after an enormous number of rounds.
https://projecteuler.net/problem=823

Approach: each number is a pile of prime factors in increasing order; a
round removes the first factor of every pile, sorts the removed factors
and appends them as a new pile (Bulgarian solitaire on pile lengths).
For n = 10000 the pile count settles into a period-253 cycle of 252/253,
and after a transient of about 71000 rounds the i-th smallest extracted
factor becomes periodic in time with period i (a token extracted at rank
i returns after i rounds at the same rank).  An embedded C helper
simulates 100000 rounds and records the last 253 extracted rows; the
state after m = 10^16 rounds is then reconstructed pile by pile: the
pile of age a is the suffix of the row extracted at time m-a, whose
entries are read from the recorded rows by their periods.

Answer: 865849519
"""
import os
import subprocess
import tempfile

MOD = 1234567891

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int *a; int len; int idx; } Pile;
static int cmpint(const void *x, const void *y) {
    int a = *(const int *)x, b = *(const int *)y;
    return (a > b) - (a < b);
}
int main(void) {
    int n = 10000;
    long long rounds = 100000;
    int *spf = malloc((n + 1) * sizeof(int));
    for (int i = 0; i <= n; i++) spf[i] = i;
    for (int i = 2; i * i <= n; i++) if (spf[i] == i)
        for (int j = i * i; j <= n; j += i) if (spf[j] == j) spf[j] = i;
    Pile *piles = malloc(20000 * sizeof(Pile));
    int k = 0;
    int *pool = malloc((1 << 24) * sizeof(int));
    int poolpos = 0;
    for (int j = 2; j <= n; j++) {
        int x = j, cnt = 0, tmp[32];
        while (x > 1) { int p = spf[x]; tmp[cnt++] = p; x /= p; }
        int *a = pool + poolpos; poolpos += cnt;
        memcpy(a, tmp, cnt * sizeof(int));
        piles[k++] = (Pile){a, cnt, 0};
    }
    int *ext = malloc(20000 * sizeof(int));
    static int rows[300][300];
    static int rowk[300];
    for (long long t = 1; t <= rounds; t++) {
        int nk = 0, oldk = k;
        for (int i = 0; i < k; i++) {
            Pile *p = &piles[i];
            ext[i] = p->a[p->idx++];
            if (p->idx < p->len) piles[nk++] = *p;
        }
        int desc = 1;
        for (int i = 1; i < oldk; i++) if (ext[i] > ext[i - 1]) { desc = 0; break; }
        if (desc) {
            for (int i = 0, j = oldk - 1; i < j; i++, j--) {
                int tmp = ext[i]; ext[i] = ext[j]; ext[j] = tmp;
            }
        } else {
            qsort(ext, oldk, sizeof(int), cmpint);
        }
        if (oldk <= 300) {
            int slot = (int)(t % 300);
            rowk[slot] = oldk;
            memcpy(rows[slot], ext, oldk * sizeof(int));
        }
        if (poolpos + oldk >= (1 << 24)) poolpos = 0;
        int *a = pool + poolpos; poolpos += oldk;
        memcpy(a, ext, oldk * sizeof(int));
        piles[nk++] = (Pile){a, oldk, 0};
        k = nk;
    }
    for (long long t = rounds - 252; t <= rounds; t++) {
        int slot = (int)(t % 300);
        printf("%lld %d", t, rowk[slot]);
        for (int i = 0; i < rowk[slot]; i++) printf(" %d", rows[slot][i]);
        printf("\n");
    }
    return 0;
}
"""


def solve(m=10**16):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True).stdout
    rows = {}
    for line in out.splitlines():
        parts = list(map(int, line.split()))
        rows[parts[0]] = parts[2:]

    def entry(i, s):
        # i-th smallest extracted factor at time s, period i in s.
        for t, row in rows.items():
            if t % i == s % i and len(row) >= i:
                return row[i - 1]
        raise ValueError((i, s))

    def pile_count(s):
        for t, row in rows.items():
            if t % 253 == s % 253:
                return len(row)
        raise ValueError(s)

    total = 0
    for age in range(253):
        s = m - age
        ks = pile_count(s)
        if age >= ks:
            continue
        prod = 1
        for i in range(age + 1, ks + 1):
            prod = prod * entry(i, s) % MOD
        total = (total + prod) % MOD
    print(total)
    return total


if __name__ == "__main__":
    solve()
