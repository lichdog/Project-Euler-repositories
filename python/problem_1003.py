"""Problem 1003: Sum of sad integers whose singletons lie below position 80.
Approach: Write a_i for the stones at position i, t_i = floor(a_i/2),
s_i = a_i mod 2 and u_i = t_i - t_{i-1} (t_{-1}=0).  The process gives
2u_i + u_{i-1} + u_{i-2} = -s_i for i>=1, with u_{-1}=0.  For a sad integer
with singleton support below k, s_i=0 for i>=k; the homogeneous recurrence
then forces u_{k-2}=u_{k-1}=0 (its characteristic roots have modulus
1/sqrt(2), so the integer sequence u_i is eventually 0, and one descends).
Hence a sad integer is determined by a gap-at-least-3 singleton pattern
s_0..s_{k-1} whose backward recurrence from u_{k-2}=u_{k-1}=0 ends with
u_{-1}=0; then n=2u_0+s_0.  Splitting the pattern in half, the upper half
determines (u_{m-1},u_{m-2}) and the lower half an affine condition
P*u_{m-1}+Q*u_{m-2}+R=0, so a meet-in-the-middle join in embedded C finds
all candidate patterns.  Every candidate is verified by direct simulation.
This reproduces S(14)=159 and S(30)=33438.
Answer: 16561580535729
Link: https://projecteuler.net/problem=1003
"""
import pathlib
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct { long long key; uint64_t mask; } Entry;
static Entry *upper, *lower;
static size_t nupper, nlower, capupper, caplower;
static int K, M;
static long long Pcoef, Qcoef;
static void push(Entry **arr, size_t *n, size_t *cap, long long key, uint64_t mask) {
    if (*n >= *cap) {
        *cap = *cap ? *cap * 2 : 1024;
        *arr = realloc(*arr, *cap * sizeof(Entry));
    }
    (*arr)[*n].key = key;
    (*arr)[*n].mask = mask;
    (*n)++;
}
/* Choose s_i for i=K-1 down to M; at step i, u_i and u_{i-1} are known. */
static void enum_upper(int i, long long ui, long long uim1, int cooldown, uint64_t mask) {
    if (i < M) {
        push(&upper, &nupper, &capupper, Pcoef * ui + Qcoef * uim1, mask);
        return;
    }
    enum_upper(i - 1, uim1, -2 * ui - uim1, cooldown > 0 ? cooldown - 1 : 0, mask);
    if (cooldown == 0)
        enum_upper(i - 1, uim1, -1 - 2 * ui - uim1, 2, mask | (1ULL << (i - M)));
}
/* Choose s_i for i=M-1 down to 1 with u_{M-1}=u_{M-2}=0; R=u_{-1}. */
static void enum_lower(int i, long long ui, long long uim1, int cooldown, uint64_t mask) {
    if (i == 0) {
        push(&lower, &nlower, &caplower, -uim1, mask);
        if (cooldown == 0) push(&lower, &nlower, &caplower, -uim1, mask | 1ULL);
        return;
    }
    enum_lower(i - 1, uim1, -2 * ui - uim1, cooldown > 0 ? cooldown - 1 : 0, mask);
    if (cooldown == 0)
        enum_lower(i - 1, uim1, -1 - 2 * ui - uim1, 2, mask | (1ULL << i));
}
static int cmp_entry(const void *a, const void *b) {
    long long x = ((const Entry *)a)->key, y = ((const Entry *)b)->key;
    return (x > y) - (x < y);
}
int main(int argc, char **argv) {
    K = atoi(argv[1]);
    M = K / 2;
    for (int basis = 0; basis < 2; basis++) {
        long long ui = basis == 0 ? 1 : 0;
        long long uim1 = basis == 0 ? 0 : 1;
        for (int i = M - 1; i >= 1; i--) {
            long long uim2 = -2 * ui - uim1;
            ui = uim1;
            uim1 = uim2;
        }
        if (basis == 0) Pcoef = uim1; else Qcoef = uim1;
    }
    enum_upper(K - 1, 0, 0, 0, 0);
    enum_lower(M - 1, 0, 0, 0, 0);
    qsort(upper, nupper, sizeof(Entry), cmp_entry);
    qsort(lower, nlower, sizeof(Entry), cmp_entry);
    size_t i = 0, j = 0;
    while (i < nupper && j < nlower) {
        if (upper[i].key < lower[j].key) { i++; continue; }
        if (upper[i].key > lower[j].key) { j++; continue; }
        size_t i2 = i, j2 = j;
        while (i2 < nupper && upper[i2].key == upper[i].key) i2++;
        while (j2 < nlower && lower[j2].key == lower[j].key) j2++;
        for (size_t a = i; a < i2; a++) {
            for (size_t b = j; b < j2; b++) {
                uint64_t um = upper[a].mask, lm = lower[b].mask;
                int sMm1 = (lm >> (M - 1)) & 1;
                int sMm2 = M >= 2 ? (int)((lm >> (M - 2)) & 1) : 0;
                int sM = um & 1, sMp1 = (um >> 1) & 1;
                if (sMm1 && (sM || sMp1)) continue;
                if (sMm2 && sM) continue;
                printf("%llu %llu\n", (unsigned long long)lm,
                       (unsigned long long)um);
            }
        }
        i = i2;
        j = j2;
    }
    return 0;
}
"""


def _candidate_n(s, k):
    u = {k - 2: 0, k - 1: 0}
    for i in range(k - 1, 0, -1):
        u[i - 2] = -s[i] - 2 * u[i] - u[i - 1]
    if u.get(-1) != 0:
        return None
    n = 2 * u[0] + s[0]
    if n <= 0:
        return None
    a = [0] * 600
    a[0] = n
    singles = []
    for i in range(500):
        if a[i] % 2:
            singles.append(i)
        t = a[i] // 2
        a[i + 1] += t
        a[i + 3] += t
    if singles != [i for i in range(k) if s[i]]:
        return None
    return n


def S(k):
    with tempfile.TemporaryDirectory() as td:
        src = pathlib.Path(td) / "mitm.c"
        exe = pathlib.Path(td) / "mitm"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.check_output([str(exe), str(k)]).decode()
    m = k // 2
    total = 0
    for line in out.splitlines():
        lm, um = map(int, line.split())
        s = [0] * k
        for i in range(m):
            s[i] = (lm >> i) & 1
        for i in range(m, k):
            s[i] = (um >> (i - m)) & 1
        n = _candidate_n(s, k)
        if n is not None:
            total += n
    return total


def solve():
    return S(80)


if __name__ == "__main__":
    assert S(14) == 159
    assert S(30) == 33438
    print(solve())
