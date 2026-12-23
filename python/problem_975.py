"""Problem 975: Sum of total height variation along the connecting path in the cube for prime pairs between 500 and 1000.
Approach: The path lies in rectangles formed by consecutive critical points of the two height functions H_{a,b} and H_{c,d}; inside each rectangle it is parametrised by height z over the overlap of the two critical-value ranges, so its height variation there is the overlap length. Starting from the rectangle at the origin, the path is followed deterministically: at the end of each overlap it crosses into the adjacent rectangle (both indices change at a coincident critical value, e.g. the centre). Critical points are the merged arithmetic progressions from H' = 0, and critical values are evaluated with exactly reduced cosine arguments. An embedded C helper walks all prime pairs.
Answer: 88597366.47748
Link: https://projecteuler.net/problem=975
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static const double PI = 3.14159265358979323846;

/* cos(pi * num / den) with the argument reduced exactly. */
static double cos_pi_frac(long long num, long long den) {
    long long q = num / den, r = num % den;
    double c = cos(PI * (double)r / (double)den);
    return (q & 1) ? -c : c;
}

/* Critical values of H_{a,b} at 0, its critical points, and 1.
   Returns the number of values (branches + 1). */
static int critvals(int a, int b, double *v) {
    if (a > b) { int t = a; a = b; b = t; }
    int s = a + b, d = b - a, k1 = 1, k2 = 0, m = 0;
    v[m++] = 0;
    while (k1 < s / 2 || (d > 0 && k2 < d / 2)) {
        long long num, den;
        int take1;
        if (d == 0 || k2 >= d / 2) take1 = 1;
        else if (k1 >= s / 2) take1 = 0;
        else {
            long long left = 2LL * k1 * d;
            long long right = (long long)(2 * k2 + 1) * s;
            if (left < right) take1 = 1;
            else if (left > right) take1 = 0;
            else {
                /* Coincident critical point (the centre x = 1/2). */
                num = 2LL * k1; den = s; k1++; k2++;
                v[m++] = 0.5 - (b * cos_pi_frac((long long)a * num, den)
                                + a * cos_pi_frac((long long)b * num, den))
                               / (2.0 * s);
                continue;
            }
        }
        if (take1) { num = 2LL * k1; den = s; k1++; }
        else { num = 2LL * k2 + 1; den = d; k2++; }
        v[m++] = 0.5 - (b * cos_pi_frac((long long)a * num, den)
                        + a * cos_pi_frac((long long)b * num, den))
                       / (2.0 * s);
    }
    v[m++] = 1;
    return m;
}

static long double path_variation(int a, int b, int c, int d) {
    static double v[8192], w[8192];
    static double vlo[8192], vhi[8192], wlo[8192], whi[8192];
    static int vdirlo[8192], wdirlo[8192];
    int nv = critvals(a, b, v), nw = critvals(c, d, w);
    for (int i = 0; i < nv - 1; i++) {
        if (v[i] < v[i + 1]) { vlo[i] = v[i]; vhi[i] = v[i + 1]; vdirlo[i] = -1; }
        else { vlo[i] = v[i + 1]; vhi[i] = v[i]; vdirlo[i] = 1; }
    }
    for (int j = 0; j < nw - 1; j++) {
        if (w[j] < w[j + 1]) { wlo[j] = w[j]; whi[j] = w[j + 1]; wdirlo[j] = -1; }
        else { wlo[j] = w[j + 1]; whi[j] = w[j]; wdirlo[j] = 1; }
    }
    int i = 0, j = 0, atlo = 1;
    long double total = 0;
    while (1) {
        double lo = vlo[i] > wlo[j] ? vlo[i] : wlo[j];
        double hi = vhi[i] < whi[j] ? vhi[i] : whi[j];
        total += (long double)(hi - lo);
        if (i == nv - 2 && j == nw - 2 && atlo) break;
        int di = 0, dj = 0;
        if (atlo) {
            if (vhi[i] < whi[j] - 1e-12) di = -vdirlo[i];
            else if (whi[j] < vhi[i] - 1e-12) dj = -wdirlo[j];
            else { di = -vdirlo[i]; dj = -wdirlo[j]; }
        } else {
            if (vlo[i] > wlo[j] + 1e-12) di = vdirlo[i];
            else if (wlo[j] > vlo[i] + 1e-12) dj = wdirlo[j];
            else { di = vdirlo[i]; dj = wdirlo[j]; }
        }
        double nxt = atlo ? hi : lo;
        i += di; j += dj;
        double lo2 = vlo[i] > wlo[j] ? vlo[i] : wlo[j];
        atlo = fabs(nxt - lo2) < 1e-12;
    }
    return total;
}

int main(int argc, char **argv) {
    if (argc == 5) {
        printf("%.12Lf\n", path_variation(atoi(argv[1]), atoi(argv[2]),
                                           atoi(argv[3]), atoi(argv[4])));
        return 0;
    }
    int lo = atoi(argv[1]), hi = atoi(argv[2]);
    int primes[1024], np = 0;
    for (int n = 2; n <= hi; n++) {
        int is_prime = 1;
        for (int d = 2; d * d <= n; d++) if (n % d == 0) is_prime = 0;
        if (is_prime && n >= lo) primes[np++] = n;
    }
    long double total = 0;
    for (int i = 0; i < np; i++)
        for (int j = i + 1; j < np; j++) {
            int p = primes[i], q = primes[j];
            total += path_variation(p, q, p, 2 * q - p);
        }
    printf("%.12Lf\n", total);
    return 0;
}
"""


def _run_c(args):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run(
            [exe, *[str(a) for a in args]], check=True, capture_output=True, text=True
        )
    return float(out.stdout.strip())


def solve():
    return f"{_run_c((500, 1000)):.5f}"


if __name__ == "__main__":
    print(solve())
