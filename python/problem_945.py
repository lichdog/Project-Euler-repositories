"""Problem 945: Count pairs a<=b<=10^7 satisfying a carryless-product XOR equation.
Approach: In GF(2)[x] the equation forces the carryless product a*b to have only odd-degree
terms.  Splitting a and b into even and odd bit positions A0,A1,B0,B1, this is
A0*B0 = x*A1*B1.  Reducing (A0,A1) by their polynomial gcd gives a key (p,q); the admissible
b are exactly those whose reduced key is a determined matching key.  An embedded C helper
computes all keys, radix-sorts by key and by matching key, and counts pairs a<=b by merging.
Answer: 83357132
Link: https://projecteuler.net/problem=945
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int deg_poly(int x) { return 31 - __builtin_clz((unsigned)x); }
static int poly_mod(int a, int b) {
    int db = deg_poly(b);
    while (a && deg_poly(a) >= db) a ^= b << (deg_poly(a) - db);
    return a;
}
static int poly_gcd(int a, int b) {
    while (b) { int r = poly_mod(a, b); a = b; b = r; }
    return a;
}
static int poly_div(int a, int b) {
    int q = 0; int db = deg_poly(b);
    while (a && deg_poly(a) >= db) {
        int s = deg_poly(a) - db;
        q ^= 1 << s;
        a ^= b << s;
    }
    return q;
}
/* radix sort uint64 array, base 2^16, 4 passes */
static void radix_sort(uint64_t *a, uint64_t *buf, size_t n) {
    static size_t cnt[65536];
    for (int pass = 0; pass < 4; pass++) {
        memset(cnt, 0, sizeof(cnt));
        for (size_t i = 0; i < n; i++) cnt[(a[i] >> (16 * pass)) & 0xffff]++;
        size_t sum = 0;
        for (int i = 0; i < 65536; i++) { size_t c = cnt[i]; cnt[i] = sum; sum += c; }
        for (size_t i = 0; i < n; i++) {
            uint64_t v = a[i];
            buf[cnt[(v >> (16 * pass)) & 0xffff]++] = v;
        }
        memcpy(a, buf, n * sizeof(uint64_t));
    }
}

int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    /* tables for splitting 12-bit chunks into even/odd bits */
    static int even_bits[4096], odd_bits[4096];
    for (int c = 0; c < 4096; c++) {
        int e = 0, o = 0;
        for (int i = 0; i < 6; i++) {
            if (c & (1 << (2 * i))) e |= 1 << i;
            if (c & (1 << (2 * i + 1))) o |= 1 << i;
        }
        even_bits[c] = e; odd_bits[c] = o;
    }
    size_t n = (size_t)N; /* a = 1..N */
    uint64_t *by_key = malloc(n * sizeof(uint64_t));
    uint64_t *by_match = malloc(n * sizeof(uint64_t));
    uint64_t *buf = malloc(n * sizeof(uint64_t));
    for (int a = 1; a <= N; a++) {
        int lo = a & 0xfff, hi = (a >> 12) & 0xfff;
        int A0 = even_bits[lo] | (even_bits[hi] << 6);
        int A1 = odd_bits[lo] | (odd_bits[hi] << 6);
        int g = poly_gcd(A0, A1);
        int p = (A0 == 0) ? 0 : poly_div(A0, g);
        int q = (A1 == 0) ? 0 : poly_div(A1, g);
        if (A0 == 0) { p = 0; q = 1; }
        if (A1 == 0) { p = 1; q = 0; }
        uint64_t key = ((uint64_t)p << 13) | (uint64_t)q;
        int p2, q2;
        if (p == 0) { p2 = 1; q2 = 0; }
        else if (q == 0) { p2 = 0; q2 = 1; }
        else if (p & 1) { p2 = q << 1; q2 = p; }
        else { p2 = q; q2 = p >> 1; }
        uint64_t match = ((uint64_t)p2 << 13) | (uint64_t)q2;
        by_key[a - 1] = (key << 24) | (uint64_t)a;
        by_match[a - 1] = (match << 24) | (uint64_t)a;
    }
    radix_sort(by_key, buf, n);
    radix_sort(by_match, buf, n);
    /* merge groups with equal key: by_match group = a values needing b in by_key group */
    long long total = (long long)N + 1; /* a = 0, b = 0..N */
    size_t i = 0, j = 0;
    while (i < n && j < n) {
        uint64_t ki = by_match[i] >> 24;
        uint64_t kj = by_key[j] >> 24;
        if (ki < kj) {
            while (i < n && (by_match[i] >> 24) == ki) i++;
        } else if (kj < ki) {
            while (j < n && (by_key[j] >> 24) == kj) j++;
        } else {
            size_t i2 = i; while (i2 < n && (by_match[i2] >> 24) == ki) i2++;
            size_t j2 = j; while (j2 < n && (by_key[j2] >> 24) == kj) j2++;
            /* a values in [i,i2), b values in [j,j2), both increasing */
            size_t ptr = j;
            for (size_t t = i; t < i2; t++) {
                int a = (int)(by_match[t] & 0xffffff);
                while (ptr < j2 && (int)(by_key[ptr] & 0xffffff) < a) ptr++;
                total += (long long)(j2 - ptr);
            }
            i = i2; j = j2;
        }
    }
    printf("%lld\n", total);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, "10000000"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())
