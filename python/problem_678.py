"""Problem 678: Count a^e + b^e = c^f with 0 < a < b, e >= 2, f >= 3, c^f <= 10^18.
https://projecteuler.net/problem=678
Approach: Writing a = d*x, b = d*y with x, y coprime forces gcd(e, f) <= 2 (otherwise Fermat's Last Theorem applies to (x^(e/g))^g + (y^(e/g))^g), so no exponent pair with gcd >= 3 occurs. Then e = 2 is counted by the sum-of-two-squares formula applied to each c^f; e = 3 by enumerating divisors s = a+b of c^f (f not divisible by 3); e >= 4 by enumerating power pairs against a hash table of perfect powers, with the e = 4, f = 3 case pre-filtered by cube residues modulo 9, 7 and 13. The enumeration runs in an embedded C helper because the e = 4 pair loop is far too large for Python.
"""
import subprocess
import tempfile
import os

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
typedef __int128 i128;
static u64 LIM;

static u64 ipow_limit(u64 base, int e) {
    i128 r = 1;
    for (int i = 0; i < e; i++) { r *= base; if (r > LIM) return LIM + 1; }
    return (u64)r;
}
static u64 iroot(u64 x, int e) {
    u64 hi = (u64)(pow((double)x, 1.0 / e) + 2);
    if (hi < 1) hi = 1;
    while (ipow_limit(hi + 1, e) <= x) hi++;
    while (hi > 0 && ipow_limit(hi, e) > x) hi--;
    return hi;
}
static int igcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }

/* smallest prime factors up to LIM^(1/3) */
static int *spf;
static void build_spf(int n) {
    spf = calloc(n + 1, sizeof(int));
    for (int i = 2; i <= n; i++) {
        if (!spf[i]) {
            spf[i] = i;
            if ((long long)i * i <= n)
                for (long long j = 1LL * i * i; j <= n; j += i)
                    if (!spf[j]) spf[j] = i;
        }
    }
    spf[1] = 1;
}
static int factorize(int c, int *p, int *a) {
    int k = 0;
    while (c > 1) {
        int prime = spf[c], cnt = 0;
        while (c % prime == 0) { c /= prime; cnt++; }
        p[k] = prime; a[k] = cnt; k++;
    }
    return k;
}

/* e = 2: representations of V = c^f as a^2 + b^2 with 0 < a < b, via
   r_2(V) = 4 * prod_{p = 1 mod 4} (v_p(V) + 1), zero if some
   p = 3 mod 4 has odd exponent; representations with a = 0 or a = b
   (4 each, when they exist) are removed before dividing by 8. */
static long long count_e2(void) {
    long long total = 0;
    for (int f = 3;; f++) {
        u64 cmax = iroot(LIM, f);
        if (cmax < 2) break;
        for (u64 c = 2; c <= cmax; c++) {
            int p[16], a[16], k = factorize((int)c, p, a);
            long long prod = 1;
            int ok = 1, vsquare = 1, v2square = 1, exp2 = 0;
            for (int i = 0; i < k; i++) {
                int e = f * a[i];
                if (p[i] % 4 == 3 && (e & 1)) ok = 0;
                if (p[i] % 4 == 1) prod *= (e + 1);
                if (e & 1) vsquare = 0;
                if (p[i] == 2) exp2 = e;
                else if (e & 1) v2square = 0;
            }
            if (!(exp2 & 1)) v2square = 0;
            if (!ok) continue;
            total += (4 * prod - 4 * vsquare - 4 * v2square) / 8;
        }
    }
    return total;
}

/* e = 3: f is not divisible by 3.  With s = a + b, s divides
   V = c^f and a*b = (s^2 - V/s) / 3, so enumerating the divisors
   s <= 2 * LIM^(1/3) of each V and testing the discriminant finds
   every pair. */
static long long e3_total;
static u64 curV, s_limit;
static int div_p[16], div_e[16], div_k;
static u64 isqrt_u64(u64 x) {
    u64 r = (u64)sqrtl((long double)x);
    while ((i128)(r + 1) * (r + 1) <= x) r++;
    while ((i128)r * r > x) r--;
    return r;
}
static void check_s(u64 s) {
    if (s < 3 || curV % s) return;
    u64 q = curV / s;
    i128 s2 = (i128)s * s;
    if (q >= s2 || (s2 - q) % 3) return;
    u64 ab = (u64)((s2 - q) / 3);
    if (!ab) return;
    i128 D = s2 - 4 * (i128)ab;
    if (D <= 0) return;
    u64 d = isqrt_u64((u64)D);
    if ((i128)d * d != D || ((s - d) & 1)) return;
    u64 a = (s - d) / 2, b = (s + d) / 2;
    if (a >= 1 && a < b && ipow_limit(a, 3) + ipow_limit(b, 3) == curV)
        e3_total++;
}
static void gen_div(int idx, u64 cur) {
    if (cur > s_limit) return;
    if (idx == div_k) { check_s(cur); return; }
    u64 val = cur;
    for (int e = 0; e <= div_e[idx]; e++) {
        gen_div(idx + 1, val);
        if (val > s_limit / (u64)div_p[idx]) break;
        val *= div_p[idx];
    }
}
static long long count_e3(void) {
    e3_total = 0;
    s_limit = 2 * iroot(LIM, 3) + 2;
    for (int f = 3;; f++) {
        u64 cmax = iroot(LIM, f);
        if (cmax < 2) break;
        if (f % 3 == 0) continue;
        for (u64 c = 2; c <= cmax; c++) {
            curV = ipow_limit(c, f);
            int p[16], a[16], k = factorize((int)c, p, a);
            div_k = k;
            for (int i = 0; i < k; i++) { div_p[i] = p[i]; div_e[i] = f * a[i]; }
            gen_div(0, 1);
        }
    }
    return e3_total;
}

/* Hash table from each perfect power c^f <= LIM (f >= 3) to a bitmask
   of the exponents f that produce it. */
#define HSIZE (1 << 21)
static u64 hkey[HSIZE];
static uint64_t hmask[HSIZE];
static char hused[HSIZE];
static void hinsert(u64 v, int f) {
    u64 h = (v * 11400714819323198485ull) >> (64 - 21);
    while (hused[h] && hkey[h] != v) h = (h + 1) & (HSIZE - 1);
    hused[h] = 1; hkey[h] = v; hmask[h] |= 1ull << f;
}
static uint64_t hlookup(u64 v) {
    u64 h = (v * 11400714819323198485ull) >> (64 - 21);
    while (hused[h]) {
        if (hkey[h] == v) return hmask[h];
        h = (h + 1) & (HSIZE - 1);
    }
    return 0;
}

/* e = 4, f >= 5 (f not divisible by 4): for each V = c^f, test
   V - a^4 against a small hash set of fourth powers. */
#define FSIZE (1 << 16)
static u64 fkey[FSIZE];
static char fused[FSIZE];
static void finsert(u64 v) {
    u64 h = (v * 11400714819323198485ull) >> (64 - 16);
    while (fused[h] && fkey[h] != v) h = (h + 1) & (FSIZE - 1);
    fused[h] = 1; fkey[h] = v;
}
static int flookup(u64 v) {
    u64 h = (v * 11400714819323198485ull) >> (64 - 16);
    while (fused[h]) {
        if (fkey[h] == v) return 1;
        h = (h + 1) & (FSIZE - 1);
    }
    return 0;
}

static long long count_e4(const u64 *pw4, u64 bmax) {
    long long total = 0;
    /* f = 3: group bases by residue mod 819 = 9*7*13 and only test
       residue pairs whose fourth powers can sum to a cube modulo
       each of 9, 7, 13 (about 5% of pairs). */
    const int M = 819;
    int *cnt = calloc(M, sizeof(int));
    for (u64 a = 1; a <= bmax; a++) cnt[a % M]++;
    int *start = malloc((M + 1) * sizeof(int));
    start[0] = 0;
    for (int r = 0; r < M; r++) start[r + 1] = start[r] + cnt[r];
    int *members = malloc((bmax + 1) * sizeof(int));
    int *fill = malloc(M * sizeof(int));
    memcpy(fill, start, M * sizeof(int));
    for (u64 a = 1; a <= bmax; a++) members[fill[a % M]++] = (int)a;
    const int mods[3] = {9, 7, 13};
    int cube_res[3][13] = {{0}};
    for (int i = 0; i < 3; i++)
        for (int c = 0; c < mods[i]; c++)
            cube_res[i][(c * c * c) % mods[i]] = 1;
    for (int r1 = 0; r1 < M; r1++) {
        for (int r2 = r1; r2 < M; r2++) {
            int allowed = 1;
            for (int i = 0; i < 3 && allowed; i++) {
                int mod = mods[i];
                int x = r1 % mod, y = r2 % mod;
                int sum = ((x * x % mod) * (x * x % mod)
                           + (y * y % mod) * (y * y % mod)) % mod;
                if (!cube_res[i][sum]) allowed = 0;
            }
            if (!allowed) continue;
            for (int i = start[r1]; i < start[r1 + 1]; i++) {
                int j0 = (r1 == r2) ? i + 1 : start[r2];
                for (int j = j0; j < start[r2 + 1]; j++) {
                    u64 s = pw4[members[i]] + pw4[members[j]];
                    if (s <= LIM && (hlookup(s) & (1ull << 3))) total++;
                }
            }
        }
    }
    free(cnt); free(start); free(members); free(fill);
    /* f >= 5, 4 not dividing f */
    for (u64 a = 1; a <= bmax; a++) finsert(pw4[a]);
    for (int f = 5;; f++) {
        u64 cmax = iroot(LIM, f);
        if (cmax < 2) break;
        if (f % 4 == 0) continue;
        for (u64 c = 2; c <= cmax; c++) {
            u64 V = ipow_limit(c, f);
            for (u64 a = 1; a <= bmax && 2 * pw4[a] < V; a++)
                if (flookup(V - pw4[a])) total++;
        }
    }
    return total;
}

static long long count_e_ge4(void) {
    for (int f = 3; f < 64; f++) {
        u64 cmax = iroot(LIM, f);
        if (cmax < 2) break;
        for (u64 c = 2; c <= cmax; c++) hinsert(ipow_limit(c, f), f);
    }
    long long total = 0;
    for (int e = 4;; e++) {
        u64 bmax = iroot(LIM, e);
        if (bmax < 2) break;
        u64 *pw = malloc((bmax + 1) * sizeof(u64));
        for (u64 i = 1; i <= bmax; i++) pw[i] = ipow_limit(i, e);
        if (e == 4) {
            total += count_e4(pw, bmax);
        } else {
            uint64_t allow = 0;
            for (int f = 3; f < 64; f++)
                if (igcd(e, f) < 3) allow |= 1ull << f;
            for (u64 b = 2; b <= bmax; b++)
                for (u64 a = 1; a < b; a++) {
                    u64 s = pw[a] + pw[b];
                    if (s > LIM) continue;
                    uint64_t m = hlookup(s) & allow;
                    if (m) total += __builtin_popcountll(m);
                }
        }
        free(pw);
    }
    return total;
}

int main(int argc, char **argv) {
    LIM = strtoull(argv[1], 0, 10);
    build_spf((int)iroot(LIM, 3) + 2);
    printf("%lld\n", count_e2() + count_e3() + count_e_ge4());
    return 0;
}
"""


def solve(limit=10 ** 18):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.c")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as fh:
            fh.write(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", exe, src, "-lm"], check=True)
        out = subprocess.run([exe, str(limit)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())
