"""Problem 958: Coprime m minimising subtraction-Euclid steps for n=10^12+39.
Approach: d(n,m)+1 is the sum A of continued-fraction quotients of n/m, and
n is the continuant of the quotient composition.  Since a continuant with
quotient sum A is at most Fib(A+1), A>=59.  The embedded C program searches
compositions by meet-in-the-middle: prefix and reversed-suffix continuant
pairs (x,y), (X,Y) must satisfy yY+xX=n, so X is determined modulo y (the
inverse of x mod y comes from the prefix matrix determinant).  Branches are
pruned by the exact maximum continuant attainable from the remaining quotient
sum (all ones).  It verifies no composition for A=59 or 60, none with first
quotient >=3 for A=61, and finds the smallest m (the continuant dropping the
first quotient) among first-quotient-2 compositions for A=61.
Answer: 367554579311
Link: https://projecteuler.net/problem=958
"""
import math
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static u64 n = 1000000000039ULL;
static u64 fib[100];
static int S, R;
static uint64_t *tkey;
static uint64_t *tmask;
static size_t tsize;
static int tbits;
static u64 sols, bestm;
static double C1[64], C2[64], D1[64], D2[64];

static void hash_insert(uint64_t key, uint64_t mask) {
    size_t h = (key * 11400714819323198485ULL) >> (64 - tbits);
    while (tkey[h]) h = (h + 1) & (tsize - 1);
    tkey[h] = key; tmask[h] = mask;
}
static void decode(uint64_t mask, int sum, int *q, int *k) {
    *k = 0;
    int cur = 1;
    for (int i = 0; i < sum - 1; i++) {
        if (mask >> i & 1) { q[(*k)++] = cur; cur = 1; } else cur++;
    }
    q[(*k)++] = cur;
}
static u64 continuant(int *q, int k) {
    __int128 a = 0, b = 1;
    for (int i = 0; i < k; i++) { __int128 nb = (__int128)q[i] * b + a; a = b; b = nb; }
    return (u64)b;
}
static void found(uint64_t pmask, uint64_t smask) {
    int pq[64], sq[64], pk, sk;
    decode(pmask, S, pq, &pk);
    decode(smask, R, sq, &sk);
    int full[128], fk = 0;
    for (int i = 0; i < pk; i++) full[fk++] = pq[i];
    for (int i = sk - 1; i >= 0; i--) full[fk++] = sq[i];
    if (continuant(full, fk) != n) { fprintf(stderr, "bad match\n"); exit(1); }
    u64 m = continuant(full + 1, fk - 1);
    sols++;
    if (m < bestm) bestm = m;
}
static void lookup(u64 x, u64 y, u64 u, int parity, uint64_t pmask) {
    u64 inv = parity ? u : (y - u) % y;
    u64 X0 = ((n % y) * inv) % y;
    for (u64 X = X0; X <= fib[R]; X += y) {
        if (!X) continue;
        if (x * X >= n) break;
        u64 Y = (n - x * X) / y;
        if (Y > fib[R + 1] || Y <= X) continue;
        uint64_t key = (Y << 32) | X;
        size_t h = (key * 11400714819323198485ULL) >> (64 - tbits);
        while (tkey[h]) {
            if (tkey[h] == key) found(pmask, tmask[h]);
            h = (h + 1) & (tsize - 1);
        }
    }
}
static void dfs_suffix(u64 x, u64 y, int rp, int pos, uint64_t mask) {
    if (!rp) { hash_insert((y << 32) | x, mask); return; }
    for (int a = 1; a <= rp; a++) {
        u64 ny = a * y + x;
        int nr = rp - a;
        double B = (double)ny * D1[nr] + (double)y * D2[nr];
        if (B < (double)n * 0.999999999999) { if (a >= 2) break; else continue; }
        uint64_t nmask = mask;
        if (pos + a < R) nmask |= 1ULL << (pos + a - 1);
        dfs_suffix(y, ny, nr, pos + a, nmask);
    }
}
static void dfs_prefix(u64 x, u64 y, u64 u, u64 v, int rp, int pos,
                       uint64_t mask, int k) {
    if (!rp) { lookup(x, y, u, k & 1, mask); return; }
    for (int a = 1; a <= rp; a++) {
        u64 ny = a * y + x;
        int nr = rp - a;
        double B = (double)ny * C1[nr] + (double)y * C2[nr];
        if (B < (double)n * 0.999999999999) { if (a >= 2) break; else continue; }
        uint64_t nmask = mask;
        if (pos + a < S) nmask |= 1ULL << (pos + a - 1);
        dfs_prefix(y, ny, a * u + v, u, nr, pos + a, nmask, k + 1);
    }
}
static void setup(int s, int r, int bits) {
    S = s; R = r; tbits = bits; tsize = (size_t)1 << bits;
    for (int nr = 0; nr < 64; nr++) {
        double xfny = nr == 0 ? 0 : (double)fib[nr];
        double xfy = nr == 0 ? 1 : (double)fib[nr - 1];
        C1[nr] = (double)fib[nr + 1] * fib[R + 1] + xfny * fib[R];
        C2[nr] = (double)fib[nr] * fib[R + 1] + xfy * fib[R];
        D1[nr] = (double)fib[nr + 1] * fib[S + 1] + xfny * fib[S];
        D2[nr] = (double)fib[nr] * fib[S + 1] + xfy * fib[S];
    }
    free(tkey); free(tmask);
    tkey = calloc(tsize, 8);
    tmask = malloc(tsize * 8);
    dfs_suffix(0, 1, R, 0, 0);
}
int main(void) {
    fib[0] = 0; fib[1] = 1;
    for (int i = 2; i < 100; i++) fib[i] = fib[i - 1] + fib[i - 2];
    /* A = 59 and 60: no compositions. */
    setup(29, 30, 20);
    sols = 0; bestm = ~0ULL;
    dfs_prefix(0, 1, 0, 1, S, 0, 0, 0);
    if (sols) { fprintf(stderr, "A=59 solution\n"); return 1; }
    setup(29, 31, 24);
    sols = 0; bestm = ~0ULL;
    dfs_prefix(0, 1, 0, 1, S, 0, 0, 0);
    if (sols) { fprintf(stderr, "A=60 solution\n"); return 1; }
    /* A = 61: first quotient 7 down to 2; stop at the first with solutions. */
    setup(33, 28, 25);
    for (int a1 = 7; a1 >= 2; a1--) {
        sols = 0; bestm = ~0ULL;
        dfs_prefix(1, a1, 1, 0, S - a1, a1, 1ULL << (a1 - 1), 1);
        if (sols) { printf("%llu\n", bestm); return 0; }
    }
    fprintf(stderr, "no A=61 solution with first quotient >= 2\n");
    return 1;
}
"""


def _steps(n, m):
    """Subtraction-Euclid steps d(n, m)."""
    steps = 0
    while n != m:
        if n > m:
            q, r = divmod(n, m)
            if r == 0:
                return steps + q - 1
            steps += q
            n = r
        else:
            n, m = m, n
    return steps


def _f_bruteforce(n, m_limit):
    best = min(
        (_steps(n, m), m) for m in range(1, m_limit) if math.gcd(n, m) == 1
    )
    return best[1]


def solve():
    assert _f_bruteforce(7, 100) == 2
    assert _f_bruteforce(89, 500) == 34
    assert _f_bruteforce(8191, 20000) == 1856
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O3", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    m = int(out.stdout.strip())
    assert math.gcd(10**12 + 39, m) == 1
    assert _steps(10**12 + 39, m) == 60
    return m


if __name__ == "__main__":
    print(solve())
