"""Problem 644: Squares on the line, f(200, 500).
https://projecteuler.net/problem=644
Approach: A gap of length x is a splitting game: placing a square of
width w in {1, sqrt(2)} leaves gaps a and x-w-a, so its Grundy number is
mex(S(x-1) union S(x-sqrt(2))) where S(s) is the set of xor values
g(a) xor g(s-a).  Grundy numbers are piecewise constant with breakpoints
m + n sqrt(2); a compiled event sweep maintains, for each xor value, how
many run pairs currently realise it, and reads off the mex at each
breakpoint up to 500.  Sam's random first move wins exactly when the two
resulting gaps have equal Grundy numbers, giving
e(L) = (L/2) [ I(L-1)/(L-1) + I(L-sqrt(2))/(L-sqrt(2)) ], where I(s) is
the measure of a in [0, s] with g(a) = g(s-a).  I is piecewise linear
(trapezoids from equal-Grundy run pairs), so e is swept over the same
breakpoints in long double, checking endpoints and interior critical
points (derivative sign changes, bisected) on every interval.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define XMAX 500
#define MMAX 502
#define NMAX 355
typedef struct { long double t; int m, n; } TimePt;
static int cmp_t(const void *a, const void *b) {
    long double x = ((TimePt *)a)->t, y = ((TimePt *)b)->t;
    return (x > y) - (x < y);
}
static TimePt pts[200000];
static int npts = 0;
static int bucket_id[MMAX][NMAX];
typedef struct { short xr; signed char delta; } Event;
typedef struct { Event *a; int n, cap; } Vec;
static Vec buckets[200000];
static void push_event(int m, int n, int xr, int delta) {
    if (m < 0 || m >= MMAX || n < 0 || n >= NMAX) return;
    long double t = m + n * sqrtl(2.0L);
    if (t > XMAX + 1e-12L) return;
    int id = bucket_id[m][n];
    if (id < 0) return;
    Vec *v = &buckets[id];
    if (v->n >= v->cap) {
        v->cap = v->cap ? v->cap * 2 : 16;
        v->a = realloc(v->a, v->cap * sizeof(Event));
    }
    v->a[v->n].xr = (short)xr;
    v->a[v->n].delta = (signed char)delta;
    v->n++;
}
typedef struct { long double l, r; int lm, ln, rm, rn, g; } Run;
static Run runs[10000];
static int nruns = 0;
static int cnt[1024];
static int mex(void) {
    int i = 0;
    while (i < 1024 && cnt[i] > 0) i++;
    return i;
}
static int deltaI[MMAX][NMAX];
static long double e_of_L(long double L, long double prev,
                          long double I1, long double a1,
                          long double I2, long double a2) {
    long double c = sqrtl(2.0L);
    long double i1 = I1 + a1 * (L - prev);
    long double i2 = I2 + a2 * (L - prev);
    return L / 2.0L * (i1 / (L - 1.0L) + i2 / (L - c));
}
static long double de_of_L(long double L, long double prev,
                           long double I1, long double a1,
                           long double I2, long double a2) {
    long double c = sqrtl(2.0L);
    long double i1 = I1 + a1 * (L - prev);
    long double i2 = I2 + a2 * (L - prev);
    long double F = i1 / (L - 1.0L) + i2 / (L - c);
    long double dF = a1 / (L - 1.0L) - i1 / ((L - 1.0L) * (L - 1.0L))
                   + a2 / (L - c) - i2 / ((L - c) * (L - c));
    return 0.5L * (F + L * dF);
}
int main(void) {
    long double sq2 = sqrtl(2.0L);
    for (int m = 0; m < MMAX; m++)
        for (int n = 0; n < NMAX; n++) {
            bucket_id[m][n] = -1;
            long double t = m + n * sq2;
            if (t <= XMAX + 1e-12L) {
                pts[npts].t = t; pts[npts].m = m; pts[npts].n = n; npts++;
            }
        }
    qsort(pts, npts, sizeof(TimePt), cmp_t);
    for (int i = 0; i < npts; i++) bucket_id[pts[i].m][pts[i].n] = i;
    /* First Grundy run: g = 0 from 0. */
    int curg = 0;
    runs[0].l = 0; runs[0].lm = 0; runs[0].ln = 0; runs[0].g = 0;
    nruns = 1;
    for (int q = 0; q < nruns; q++) {
        int xr = runs[0].g ^ runs[q].g;
        push_event(runs[0].lm + runs[q].lm + 1, runs[0].ln + runs[q].ln, xr, +1);
        push_event(runs[0].lm + runs[q].lm, runs[0].ln + runs[q].ln + 1, xr, +1);
    }
    for (int i = 0; i < npts; i++) {
        long double t = pts[i].t;
        if (t <= 1e-18L) continue;
        Vec *v = &buckets[i];
        for (int e = 0; e < v->n; e++) cnt[v->a[e].xr] += v->a[e].delta;
        int ng = mex();
        if (ng != curg) {
            Run *cr = &runs[nruns - 1];
            cr->r = t; cr->rm = pts[i].m; cr->rn = pts[i].n;
            for (int q = 0; q < nruns; q++) {
                int xr = cr->g ^ runs[q].g;
                push_event(cr->rm + runs[q].rm + 1, cr->rn + runs[q].rn, xr, -1);
                push_event(cr->rm + runs[q].rm, cr->rn + runs[q].rn + 1, xr, -1);
            }
            curg = ng;
            runs[nruns].l = t; runs[nruns].lm = pts[i].m;
            runs[nruns].ln = pts[i].n; runs[nruns].g = ng;
            nruns++;
            int p = nruns - 1;
            for (int q = 0; q < nruns; q++) {
                int xr = runs[p].g ^ runs[q].g;
                push_event(runs[p].lm + runs[q].lm + 1, runs[p].ln + runs[q].ln, xr, +1);
                push_event(runs[p].lm + runs[q].lm, runs[p].ln + runs[q].ln + 1, xr, +1);
            }
        }
    }
    runs[nruns - 1].r = XMAX;
    runs[nruns - 1].rm = XMAX;
    runs[nruns - 1].rn = 0;
    /* Slope changes of I(s) from ordered equal-Grundy run pairs. */
    for (int i = 0; i < nruns; i++)
        for (int j = 0; j < nruns; j++)
            if (runs[i].g == runs[j].g) {
                int m, n;
                m = runs[i].lm + runs[j].lm; n = runs[i].ln + runs[j].ln;
                if (m < MMAX && n < NMAX) deltaI[m][n] += 1;
                m = runs[i].lm + runs[j].rm; n = runs[i].ln + runs[j].rn;
                if (m < MMAX && n < NMAX) deltaI[m][n] -= 1;
                m = runs[i].rm + runs[j].lm; n = runs[i].rn + runs[j].ln;
                if (m < MMAX && n < NMAX) deltaI[m][n] -= 1;
                m = runs[i].rm + runs[j].rm; n = runs[i].rn + runs[j].rn;
                if (m < MMAX && n < NMAX) deltaI[m][n] += 1;
            }
    long double ranges[3][2] = {{2, 10}, {10, 20}, {200, 500}};
    long double best[3] = {0, 0, 0};
    long double bestL[3] = {0, 0, 0};
    long double I1 = 0, I2 = 0;
    long long a1 = 0, a2 = 0;
    long double prev = 0;
    for (int i = 0; i < npts; i++) {
        long double t = pts[i].t;
        if (t > prev) {
            /* Interior of [prev, t]: I1, I2 linear with slopes a1, a2. */
            for (int k = 0; k < 3; k++) {
                long double lo = prev > ranges[k][0] ? prev : ranges[k][0];
                long double hi = t < ranges[k][1] ? t : ranges[k][1];
                if (lo > hi || hi <= sq2) continue;
                if (lo < sq2 + 1e-15L) lo = sq2 + 1e-15L;
                const int SUB = 16;
                long double xs[17], ds[17];
                for (int sidx = 0; sidx <= SUB; sidx++) {
                    xs[sidx] = lo + (hi - lo) * sidx / SUB;
                    ds[sidx] = de_of_L(xs[sidx], prev, I1, (long double)a1,
                                       I2, (long double)a2);
                    long double e = e_of_L(xs[sidx], prev, I1, (long double)a1,
                                           I2, (long double)a2);
                    if (e > best[k]) { best[k] = e; bestL[k] = xs[sidx]; }
                }
                for (int sidx = 0; sidx < SUB; sidx++) {
                    if ((ds[sidx] > 0 && ds[sidx + 1] < 0) ||
                        (ds[sidx] < 0 && ds[sidx + 1] > 0)) {
                        long double xl = xs[sidx], xh = xs[sidx + 1];
                        long double dl = ds[sidx];
                        for (int it = 0; it < 100; it++) {
                            long double xm = (xl + xh) / 2.0L;
                            long double dm = de_of_L(xm, prev, I1, (long double)a1,
                                                     I2, (long double)a2);
                            if ((dl > 0 && dm > 0) || (dl < 0 && dm < 0)) {
                                xl = xm; dl = dm;
                            } else {
                                xh = xm;
                            }
                        }
                        long double xm = (xl + xh) / 2.0L;
                        long double e = e_of_L(xm, prev, I1, (long double)a1,
                                               I2, (long double)a2);
                        if (e > best[k]) { best[k] = e; bestL[k] = xm; }
                    }
                }
            }
        }
        I1 += (long double)a1 * (t - prev);
        I2 += (long double)a2 * (t - prev);
        prev = t;
        if (t > sq2) {
            long double e = t / 2.0L * (I1 / (t - 1.0L) + I2 / (t - sq2));
            for (int k = 0; k < 3; k++)
                if (t >= ranges[k][0] && t <= ranges[k][1] && e > best[k]) {
                    best[k] = e; bestL[k] = t;
                }
        }
        int m = pts[i].m, n = pts[i].n;
        if (m >= 1) a1 += deltaI[m - 1][n];
        if (n >= 1) a2 += deltaI[m][n - 1];
    }
    for (int k = 0; k < 3; k++)
        printf("%.12Lf %.12Lf\n", best[k], bestL[k]);
    return 0;
}
"""


def f_values():
    """[(f(2,10), argmax), (f(10,20), argmax), (f(200,500), argmax)]."""
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", exe, src, "-lm"], check=True)
        out = subprocess.run([exe], capture_output=True, text=True, check=True)
    return [tuple(float(x) for x in line.split()) for line in out.stdout.splitlines()]


def solve():
    return f"{f_values()[2][0]:.8f}"


if __name__ == "__main__":
    print(solve())
