"""Problem 513: Integral-sided triangles with integral median to the longest side, c <= 100000.
https://projecteuler.net/problem=513
Approach: Write s1=(a+b)/2, d1=(b-a)/2, c1=c/2 and m for the median, so
s1^2+d1^2=c1^2+m^2.  With X=s1-c1, Y=s1+c1, e=m-d1, f=m+d1 this becomes
ef=XY, together with f-e<=Y-3X and Y-X=c.  Writing e=g e', X=g x' with
e',x' coprime gives f=k x', Y=k e' for some k; put d=e'-x' and
h=(k-g)/2 (parity forces g,k to have the same parity, and d even when g is
odd).  The inequalities are then equivalent to x' being coprime to d and
lying between ceil(dg/(2h)) and min(floor((n-d(g+2h))/(2h)), d+floor(dh/g)),
with d(g+h)<=n/2.  Summing over d,g,h and counting such x' by prefix counts
for small d and inclusion-exclusion for large d, in a small compiled helper,
gives the count.
"""
import os
import re
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
static int N, half;
static int *spf;

static long long count_small_d(int d) {
    int *pref = malloc((half + 1) * sizeof(int));
    unsigned char *good = malloc(half + 1);
    memset(good, 1, half + 1);
    good[0] = 0;
    int x = d;
    while (x > 1) {
        int p = spf[x];
        while (x % p == 0) x /= p;
        for (int m = p; m <= half; m += p) good[m] = 0;
    }
    pref[0] = 0;
    for (int i = 1; i <= half; i++) pref[i] = pref[i - 1] + good[i];
    free(good);
    long long total = 0;
    int hmax = half / d;
    #pragma omp parallel for schedule(dynamic, 64) reduction(+:total)
    for (int h = 1; h < hmax; h++) {
        int gmax = (int)((1.0 + sqrt(3.0)) * h) + 1;
        int lim = hmax - h;
        if (gmax > lim) gmax = lim;
        double inv2h = 1.0 / (2.0 * h);
        int dh = d * h;
        for (int g = 1; g <= gmax; g++) {
            if ((d & 1) && (g & 1)) continue;
            int L = (int)ceil(d * g * inv2h - 1e-9);
            int U1 = (int)floor((N - d * g - 2 * dh) * inv2h + 1e-9);
            int U2 = d + dh / g;
            int U = U1 < U2 ? U1 : U2;
            if (U > half) U = half;
            if (U >= L) total += pref[U] - pref[L - 1];
        }
    }
    free(pref);
    return total;
}

static long long count_large_d(int d) {
    int primes[8], np = 0, x = d;
    while (x > 1) {
        int p = spf[x];
        primes[np++] = p;
        while (x % p == 0) x /= p;
    }
    int divs[64], mus[64], nd = 1;
    divs[0] = 1;
    mus[0] = 1;
    for (int i = 0; i < np; i++) {
        int cur = nd;
        for (int j = 0; j < cur; j++) {
            divs[nd] = divs[j] * primes[i];
            mus[nd] = -mus[j];
            nd++;
        }
    }
    long long total = 0;
    int hmax = half / d;
    for (int h = 1; h < hmax; h++) {
        int gmax = (int)((1.0 + sqrt(3.0)) * h) + 1;
        int lim = hmax - h;
        if (gmax > lim) gmax = lim;
        double inv2h = 1.0 / (2.0 * h);
        int dh = d * h;
        for (int g = 1; g <= gmax; g++) {
            if ((d & 1) && (g & 1)) continue;
            int L = (int)ceil(d * g * inv2h - 1e-9);
            int U1 = (int)floor((N - d * g - 2 * dh) * inv2h + 1e-9);
            int U2 = d + dh / g;
            int U = U1 < U2 ? U1 : U2;
            if (U > half) U = half;
            if (U < L) continue;
            long long cnt = 0;
            for (int i = 0; i < nd; i++) {
                int e = divs[i];
                cnt += mus[i] * (U / e - (L - 1) / e);
            }
            total += cnt;
        }
    }
    return total;
}

int main(int argc, char **argv) {
    N = atoi(argv[1]);
    half = N / 2;
    spf = calloc(half + 1, sizeof(int));
    for (int i = 2; i <= half; i++) {
        if (!spf[i]) {
            spf[i] = i;
            if ((long long)i * i <= half)
                for (long long j = 1LL * i; j <= half; j += i)
                    if (!spf[j]) spf[j] = i;
        }
    }
    spf[1] = 1;
    long long total = 0;
    int d0 = 128;
    if (d0 > half) d0 = half;
    for (int d = 1; d <= d0; d++) total += count_small_d(d);
    long long large = 0;
    #pragma omp parallel for schedule(dynamic, 16) reduction(+:large)
    for (int d = d0 + 1; d <= half; d++) large += count_large_d(d);
    total += large;
    printf("total=%lld\n", total);
    return 0;
}
"""


def solve(n=100000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "integral_median.c")
        binary = os.path.join(tmp, "integral_median")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source, "-lm"],
            check=True,
        )
        env = dict(os.environ, OMP_NUM_THREADS=str(os.cpu_count() or 1))
        output = subprocess.check_output([binary, str(n)], text=True, env=env)
    return int(re.search(r"total=(\d+)", output).group(1))


if __name__ == "__main__":
    print(solve())
