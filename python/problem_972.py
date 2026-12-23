"""Problem 972: Ordered triples of distinct rational points in the unit disc, with denominators at most 12, lying on a common hyperbolic geodesic.
Approach: The Moebius map sending a point P to the origin sends geodesics through P to diameters, so two other points Q, R lie on a geodesic with P exactly when their images are in the same or opposite directions. For each P the other points are grouped by the reduced integer direction of (Q - P)(1 - P * conj(Q)) (complex arithmetic), and a group of size s contributes s(s-1) ordered triples with first point P. An embedded C helper enumerates the points and groups directions with a hash table.
Answer: 3575508
Link: https://projecteuler.net/problem=972
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long llgcd(long long a, long long b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b) { long long t = a % b; a = b; b = t; }
    return a;
}

#define HSIZE 16384
static long long hkey_x[HSIZE], hkey_y[HSIZE];
static int hcount[HSIZE];
static int hused[HSIZE];

int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    /* Rational coordinates with denominator at most N, in (-1, 1). */
    int vals_num[256], vals_den[256], nvals = 0;
    for (int q = 1; q <= N; q++)
        for (int p = -q + 1; p < q; p++) {
            if (llgcd(p, q) != 1 && p != 0) continue;
            if (p == 0 && q != 1) continue;
            vals_num[nvals] = p;
            vals_den[nvals] = q;
            nvals++;
        }
    static int A[20000], B[20000], L[20000];
    int npts = 0;
    for (int i = 0; i < nvals; i++)
        for (int j = 0; j < nvals; j++) {
            long long a = vals_num[i], b = vals_den[i];
            long long c = vals_num[j], d = vals_den[j];
            if (a * a * d * d + c * c * b * b >= b * b * d * d) continue;
            long long l = b / llgcd(b, d) * d;
            A[npts] = (int)(a * (l / b));
            B[npts] = (int)(c * (l / d));
            L[npts] = (int)l;
            npts++;
        }
    long long total = 0;
    for (int i = 0; i < npts; i++) {
        int nused = 0;
        for (int j = 0; j < npts; j++) {
            if (j == i) continue;
            long long ax = (long long)A[j] * L[i] - (long long)A[i] * L[j];
            long long ay = (long long)B[j] * L[i] - (long long)B[i] * L[j];
            long long bx = (long long)L[i] * L[j] - (long long)A[i] * A[j]
                           - (long long)B[i] * B[j];
            long long by = (long long)A[i] * B[j] - (long long)B[i] * A[j];
            long long dx = ax * bx - ay * by;
            long long dy = ax * by + ay * bx;
            long long g = llgcd(dx, dy);
            dx /= g; dy /= g;
            if (dx < 0 || (dx == 0 && dy < 0)) { dx = -dx; dy = -dy; }
            unsigned long long h = (unsigned long long)(dx + 1000000007LL) * 1000003ULL
                                   ^ (unsigned long long)(dy + 2000000011LL);
            h ^= h >> 33;
            int slot = (int)(h & (HSIZE - 1));
            while (hcount[slot] > 0 && (hkey_x[slot] != dx || hkey_y[slot] != dy))
                slot = (slot + 1) & (HSIZE - 1);
            if (hcount[slot] == 0) {
                hkey_x[slot] = dx;
                hkey_y[slot] = dy;
                hused[nused++] = slot;
            }
            hcount[slot]++;
        }
        for (int t = 0; t < nused; t++) {
            long long s = hcount[hused[t]];
            total += s * (s - 1);
            hcount[hused[t]] = 0;
        }
    }
    printf("%lld\n", total);
    return 0;
}
"""


def count_triples(n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, str(n)], check=True, capture_output=True, text=True)
    return int(out.stdout.strip())


def solve():
    return count_triples(12)


if __name__ == "__main__":
    print(solve())
