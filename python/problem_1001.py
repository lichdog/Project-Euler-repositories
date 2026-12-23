"""Problem 1001: Count non-crossing subsets of the given 20000 chords modulo 1003443221.
Approach: For a chord c let inside[c] be the number of non-crossing subsets
strictly inside c.  Processing chords by increasing length, a scan of the
interior of c evaluates F(i, r_c-1) for decreasing i: a left endpoint a with
r_a < r_c may be skipped, or taken together with any subset inside a and any
subset after r_a.  Only inside[a] is needed from smaller chords, so the total
work is the sum of chord lengths.  The same scan over the whole array gives
the answer.  The scan is done in embedded C; it was checked against brute
force on random small arrays and against the two examples (3 and 86).
Answer: 256899492
Link: https://projecteuler.net/problem=1001
"""
import pathlib
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static const uint32_t MOD = 1003443221u;
static uint64_t MU;
static inline uint32_t modmul(uint32_t a, uint32_t b) {
    uint64_t x = (uint64_t)a * b;
    uint64_t q = (uint64_t)(((unsigned __int128)x * MU) >> 64);
    uint64_t r = x - q * MOD;
    while (r >= MOD) r -= MOD;
    return (uint32_t)r;
}
int main(void) {
    MU = (uint64_t)(((unsigned __int128)1 << 64) / MOD);
    int n;
    if (scanf("%d", &n) != 1) return 1;
    int N = 2 * n;
    int *L = malloc(n * sizeof(int));
    int *R = malloc(n * sizeof(int));
    int *left_at = malloc(N * sizeof(int));
    for (int i = 0; i < N; i++) left_at[i] = -1;
    for (int a = 0; a < n; a++) {
        if (scanf("%d %d", &L[a], &R[a]) != 2) return 1;
        left_at[L[a]] = a;
    }
    int *cnt = calloc(N + 1, sizeof(int));
    for (int a = 0; a < n; a++) cnt[R[a] - L[a]]++;
    int sum = 0;
    for (int i = 0; i <= N; i++) { int t = cnt[i]; cnt[i] = sum; sum += t; }
    int *order = malloc(n * sizeof(int));
    for (int a = 0; a < n; a++) order[cnt[R[a] - L[a]]++] = a;
    uint32_t *inside = malloc(n * sizeof(uint32_t));
    uint32_t *f = malloc((N + 1) * sizeof(uint32_t));
    for (int oi = 0; oi < n; oi++) {
        int c = order[oi], lc = L[c], rc = R[c];
        f[rc] = 1;
        for (int i = rc - 1; i > lc; i--) {
            int a = left_at[i];
            uint32_t val = f[i + 1];
            if (a >= 0 && R[a] < rc) {
                val += modmul(inside[a], f[R[a] + 1]);
                if (val >= MOD) val -= MOD;
            }
            f[i] = val;
        }
        inside[c] = f[lc + 1];
    }
    f[N] = 1;
    for (int i = N - 1; i >= 0; i--) {
        int a = left_at[i];
        uint32_t val = f[i + 1];
        if (a >= 0) {
            val += modmul(inside[a], f[R[a] + 1]);
            if (val >= MOD) val -= MOD;
        }
        f[i] = val;
    }
    printf("%u\n", f[0]);
    return 0;
}
"""


def connectivity(array):
    pos = {}
    for i, v in enumerate(array):
        pos.setdefault(v, []).append(i)
    chords = list(pos.values())
    inp = f"{len(chords)}\n" + "\n".join(f"{l} {r}" for l, r in chords) + "\n"
    with tempfile.TemporaryDirectory() as td:
        src = pathlib.Path(td) / "sol.c"
        exe = pathlib.Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.check_output([str(exe)], input=inp.encode())
    return int(out)


def solve():
    data = pathlib.Path(__file__).with_name("data") / "1001_input.txt"
    array = list(map(int, data.read_text().strip().split(",")))
    return connectivity(array)


if __name__ == "__main__":
    assert connectivity([0, 1, 0, 1]) == 3
    assert connectivity(
        [0, 1, 2, 3, 1, 4, 0, 5, 4, 2, 6, 7, 3, 8, 6, 5, 9, 8, 9, 7]
    ) == 86
    print(solve())
